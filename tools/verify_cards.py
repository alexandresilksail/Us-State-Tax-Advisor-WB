# -*- coding: utf-8 -*-
"""名片校验器（V1.0 / schema 1）。

规则按 schema_version 分派：RULES = {1: rule_set_1}。
schema 1 名片 = 「可被机器证明的官方入口目录」：
只保留机关入口（title/h1 级锚点）与主题入口（标题级锚点），
不含个税/销售税/否定性判断/SST/便利规则等结构结论（属 V2.0）。

用法：
  python tools/verify_cards.py [--cache <页面缓存目录>] [--json <报告路径>]
退出码 0 = 全部通过；1 = 存在错误。
"""
import argparse
import datetime as dt
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
import zlib
from html.parser import HTMLParser

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("需要 PyYAML：pip install pyyaml")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "us-state-tax-advisor")
STATES_DIR = os.path.join(PKG, "references", "states")
INTERSTATE = os.path.join(PKG, "references", "interstate.yaml")

STATE_CODES = [
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL", "GA", "HI",
    "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN",
    "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH",
    "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA",
    "WV", "WI", "WY",
]

AGENCY_ROLES = ("tax", "entity", "labor_ui")
ALLOWED_KEYS = {"schema_version", "code", "name_en", "name_zh",
                "official_domains", "agencies", "topics", "extensions", "deep"}
REQUIRED_KEYS = {"schema_version", "code", "name_en", "name_zh",
                 "official_domains", "agencies", "extensions", "deep"}
# 主题键 → 锚点必须包含的主题名（任一命中即可）
TOPIC_NAMES = {
    "income_tax": ("individual income tax", "income tax"),
    "sales_use_tax": ("sales and use tax", "sales tax", "use tax"),
    "business_taxes": ("business taxes", "tax types", "taxes and fees",
                       "business tax"),
    "employer_withholding": ("employer withholding", "withholding"),
    "property_tax": ("property tax",),
    "estate_tax": ("estate tax", "inheritance tax"),
    "transfer_tax": ("transfer tax",),
    "special_taxes": ("special taxes", "excise tax", "special tax"),
    "licenses": ("business license", "licenses", "licensing", "permits"),
    "entity_registration": ("business entity", "business services",
                            "entity registration", "register a business",
                            "business registration"),
}

AGENCY_STOP_WORDS = {"of", "the", "and", "for", "to", "in", "on", "at", "by",
                     "with", "from", "a", "an", "or", "de", "del"}
NUMERIC_RE = re.compile(r"[0-9%$\u00a5\u20ac]")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
UA_SAFARI = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
             "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15")
# ---------------------------------------------------------------- 页面抓取
class _Page(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "iframe", "template", "head"}
    HEADS = {"title", "h1"}
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.title = ""
        self.h1s = []
        self.parts = []
        self._cap = None
        self._buf = []
    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in self.SKIP:
            self.depth += 1
            return
        if tag in self.HEADS:
            self._cap = tag
            self._buf = []
        if tag in ("br", "p", "li", "div"):
            self.parts.append(" ")
    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in self.SKIP:
            if self.depth:
                self.depth -= 1
            return
        if self._cap == tag:
            txt = re.sub(r"\s+", " ", "".join(self._buf)).strip()
            if tag == "title" and txt and not self.title:
                self.title = txt
            elif tag == "h1" and txt:
                self.h1s.append(txt)
            self._cap = None
            self._buf = []
    def handle_data(self, data):
        if self._cap:
            self._buf.append(data)
            self._buf.append(" ")
        if not self.depth:
            self.parts.append(data)
def _pdf_text(data):
    out = []
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", data, re.S):
        raw = m.group(1)
        try:
            dec = zlib.decompress(raw)
        except Exception:
            dec = raw
        if b"BT" not in dec and b"Tj" not in dec and b"TJ" not in dec:
            continue
        parts = []
        for tm in re.finditer(rb"\((?:\\.|[^()\\])*\)", dec):
            s = tm.group(0)[1:-1]
            s = re.sub(rb"\\([nrtbf()\\])",
                       lambda x: {b"n": b" ", b"r": b" ", b"t": b" ",
                                  b"b": b"", b"f": b""}.get(x.group(1), x.group(1)), s)
            parts.append(s.decode("latin-1", "replace"))
        out.append("".join(parts))
    return re.sub(r"\s+", " ", " ".join(out)).strip()
def _opener():
    proxy = os.environ.get("EVIDENCE_PROXY", "")
    handler = (urllib.request.ProxyHandler({"http": proxy, "https": proxy})
               if proxy else urllib.request.ProxyHandler({}))
    return urllib.request.build_opener(
        handler, urllib.request.HTTPSHandler(context=ssl.create_default_context()))
def fetch(url, cache_dir="", timeout=30):
    """返回 {status, title, h1s, text, error}；命中缓存则不联网。"""
    cpath = ""
    if cache_dir:
        import hashlib
        cpath = os.path.join(cache_dir,
                             hashlib.sha256(url.encode("utf-8")).hexdigest()[:24] + ".json")
        if os.path.exists(cpath):
            try:
                return json.load(open(cpath, encoding="utf-8"))
            except Exception:
                pass
    rec = {"url": url, "status": 0, "final_url": url, "title": "",
           "h1s": [], "text": "", "error": None}
    for ua in (UA, UA_SAFARI):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": ua, "Accept": "text/html,application/xhtml+xml,*/*",
                "Accept-Language": "en-US,en;q=0.9", "Accept-Encoding": "gzip"})
            with _opener().open(req, timeout=timeout) as r:
                raw = r.read()
                if (r.headers.get("Content-Encoding") or "").lower() == "gzip":
                    import gzip
                    try:
                        raw = gzip.decompress(raw)
                    except Exception:
                        pass
                rec["status"] = r.status
                rec["final_url"] = r.geturl()
                rec["error"] = None
                ctype = (r.headers.get("Content-Type") or "").lower()
                if "pdf" in ctype or raw[:5] == b"%PDF-":
                    rec["text"] = _pdf_text(raw)
                    rec["title"] = rec["text"][:600]
                else:
                    p = _Page()
                    try:
                        p.feed(raw.decode("utf-8", "replace"))
                    except Exception:
                        pass
                    rec["title"] = p.title
                    rec["h1s"] = p.h1s[:4]
                    rec["text"] = re.sub(r"\s+", " ",
                                         " ".join(p.parts).replace("\xa0", " ")).strip()
            break
        except urllib.error.HTTPError as e:
            rec["status"] = e.code
            rec["error"] = f"HTTP {e.code}"
            if e.code in (401, 403, 429, 503):
                continue
            break
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
            break
    if cpath:
        try:
            os.makedirs(cache_dir, exist_ok=True)
            json.dump(rec, open(cpath, "w", encoding="utf-8"), ensure_ascii=False)
        except Exception:
            pass
    return rec
# ---------------------------------------------------------------- 通用工具
def host_of(url):
    try:
        h = urllib.parse.urlparse(url).netloc.lower().split(":")[0]
    except Exception:
        return ""
    return h[4:] if h.startswith("www.") else h
def domain_ok(url, domains):
    h = host_of(url)
    return any(h == d or h.endswith("." + d) for d in domains)
def title_text(rec):
    return " | ".join([rec.get("title") or ""] + list(rec.get("h1s") or []))
def has_num(s):
    return bool(NUMERIC_RE.search(s or ""))
def valid_date(s):
    try:
        return dt.date.fromisoformat(str(s))
    except Exception:
        return None
# ---------------------------------------------------------------- schema 1
def rule_set_1(card, code, errs, warns, fetch_cache, fetches):
    """schema 1：机关入口目录 + 主题入口目录。"""
    def err(msg):
        errs.append(f"[{code}] {msg}")
    for k in sorted(set(card.keys()) - ALLOWED_KEYS):
        err(f"schema 1 不允许字段 {k}（facts/结构判断属于 V2.0）")
    for k in sorted(REQUIRED_KEYS - set(card.keys())):
        err(f"缺字段 {k}")
    if card.get("schema_version") != 1:
        err(f"schema_version 必须为 1，实际 {card.get('schema_version')!r}")
    doms = card.get("official_domains")
    if not isinstance(doms, list) or not doms:
        err("official_domains 必须是非空列表")
        doms = []
    doms = [str(d).lower().strip() for d in doms if isinstance(d, str)]
    ag = card.get("agencies")
    if not isinstance(ag, dict):
        err("agencies 必须是映射")
        ag = {}
    for role in AGENCY_ROLES:
        if role not in ag:
            err(f"agencies 缺 {role}")
    for role in sorted(set(ag) - set(AGENCY_ROLES)):
        err(f"agencies 含未定义角色 {role}")
    ok_agencies = 0
    for role in AGENCY_ROLES:
        item = ag.get(role)
        if not isinstance(item, dict):
            err(f"agencies.{role} 必须是映射")
            continue
        name, url = item.get("name"), item.get("url")
        anchor, checked = item.get("anchor"), item.get("checked")
        if not isinstance(name, str) or not name.strip():
            err(f"agencies.{role}.name 缺失")
            continue
        if len(name.split()) > 10:
            err(f"agencies.{role}.name 超过 10 个词：{name!r}")
        if "." in name:
            err(f"agencies.{role}.name 含句号/句子片段：{name!r}")
        if has_num(name):
            err(f"agencies.{role}.name 含数值符号：{name!r}")
        words = name.split()
        if words and words[-1].lower() in AGENCY_STOP_WORDS:
            err(f"agencies.{role}.name 疑似片段（以介词/连词结尾）：{name!r}")
        if anchor != name:
            err(f"agencies.{role}.anchor 必须与 name 完全一致：{anchor!r} != {name!r}")
        d = valid_date(checked)
        if not d:
            err(f"agencies.{role}.checked 不是合法日期：{checked!r}")
        elif (dt.date.today() - d).days > 365:
            warns.append(f"[{code}] agencies.{role}.checked 超过 12 个月：{checked}")
        if not isinstance(url, str) or not url.startswith("http"):
            err(f"agencies.{role}.url 非法：{url!r}")
            continue
        if not domain_ok(url, doms):
            err(f"agencies.{role}.url 域名不在 official_domains：{url}")
            continue
        rec = fetch(url, cache_dir=fetch_cache)
        fetches.append({"url": url, "status": rec.get("status"),
                        "error": rec.get("error"), "role": f"agencies.{role}",
                        "state": code})
        if rec.get("status") != 200:
            err(f"agencies.{role}.url 不可访问（{rec.get('status')} "
                f"{rec.get('error') or ''}）：{url}")
            continue
        if name.lower() not in title_text(rec).lower():
            err(f"agencies.{role}.name 未出现在页面 title/h1：{url}")
            continue
        ok_agencies += 1
    topics = card.get("topics", {})
    if topics is None:
        topics = {}
    if not isinstance(topics, dict):
        err("topics 必须是映射")
        topics = {}
    for key in sorted(topics):
        if key not in TOPIC_NAMES:
            err(f"topics 含未定义主题 {key}")
    ok_topics = 0
    for key in sorted(topics):
        item = topics[key]
        if not isinstance(item, dict):
            err(f"topics.{key} 必须是映射")
            continue
        url, anchor = item.get("url"), item.get("anchor")
        checked = item.get("checked")
        if not isinstance(url, str) or not url.startswith("http"):
            err(f"topics.{key}.url 非法：{url!r}")
            continue
        if not domain_ok(url, doms):
            err(f"topics.{key}.url 域名不在 official_domains：{url}")
            continue
        if not isinstance(anchor, str) or not anchor.strip():
            err(f"topics.{key}.anchor 缺失")
            continue
        if has_num(anchor):
            err(f"topics.{key}.anchor 含数值符号：{anchor!r}")
        if not valid_date(checked):
            err(f"topics.{key}.checked 不是合法日期：{checked!r}")
        if not any(phrase in anchor.lower() for phrase in TOPIC_NAMES[key]):
            err(f"topics.{key}.anchor 未包含主题名：{anchor!r}")
            continue
        rec = fetch(url, cache_dir=fetch_cache)
        fetches.append({"url": url, "status": rec.get("status"),
                        "error": rec.get("error"), "role": f"topics.{key}",
                        "state": code})
        if rec.get("status") != 200:
            err(f"topics.{key}.url 不可访问（{rec.get('status')} "
                f"{rec.get('error') or ''}）：{url}")
            continue
        if anchor.lower() not in title_text(rec).lower():
            err(f"topics.{key}.anchor 不是页面标题级文字：{url}")
            continue
        ok_topics += 1
    if ok_agencies < 3:
        err(f"机关入口不足 3 个（合格 {ok_agencies}/3）")
    if ok_topics < 3:
        err(f"主题入口不足 3 项（合格 {ok_topics}/3）")
    if card.get("extensions") not in ({}, None):
        err("extensions 必须为空映射 {}")
    if card.get("deep", None) is not None:
        err("deep 必须为 null")
    return ok_agencies, ok_topics
RULES = {1: rule_set_1}


# ---------------------------------------------------------------- 主流程
def load_card(path):
    raw = open(path, encoding="utf-8").read()
    try:
        data = yaml.safe_load(raw)
    except Exception as e:
        return None, f"YAML 解析失败：{e}"
    if not isinstance(data, dict):
        return None, "名片根节点必须是映射"
    return data, None
def check_interstate(errs, warns, fetch_cache, fetches):
    if not os.path.exists(INTERSTATE):
        errs.append("[interstate] 缺少 references/interstate.yaml")
        return
    try:
        data = yaml.safe_load(open(INTERSTATE, encoding="utf-8"))
    except Exception as e:
        errs.append(f"[interstate] YAML 解析失败：{e}")
        return
    if not isinstance(data, dict):
        errs.append("[interstate] 根节点必须是映射")
        return
    if data.get("schema_version") != 1:
        errs.append("[interstate] schema_version 必须为 1")
    for k in sorted(set(data.keys()) - {"schema_version", "pairs"}):
        errs.append(f"[interstate] 不允许字段 {k}")
    pairs = data.get("pairs") or []
    if not isinstance(pairs, list):
        errs.append("[interstate] pairs 必须是列表")
        return
    cards = {}
    for fn in sorted(os.listdir(STATES_DIR)):
        if fn.endswith(".yaml"):
            c, _ = load_card(os.path.join(STATES_DIR, fn))
            if c:
                cards[c.get("code")] = c
    for i, pair in enumerate(pairs):
        tag = f"[interstate] pairs[{i}]"
        if not isinstance(pair, dict):
            errs.append(f"{tag} 必须是映射")
            continue
        for k in sorted(set(pair.keys()) - {"states", "scope", "source_A", "source_B"}):
            errs.append(f"{tag} 不允许字段 {k}")
        sts = pair.get("states") or []
        if len(sts) != 2:
            errs.append(f"{tag}.states 必须正好两个辖区")
            continue
        a, b = sts
        for s in (a, b):
            if s not in cards:
                errs.append(f"{tag} 引用了不存在的名片 {s}")
        if a not in cards or b not in cards:
            continue
        for side, st in (("source_A", a), ("source_B", b)):
            src = pair.get(side)
            if not isinstance(src, dict):
                errs.append(f"{tag}.{side} 必须是映射")
                continue
            url, anchor = src.get("url"), src.get("anchor")
            if not isinstance(url, str) or not url.startswith("http"):
                errs.append(f"{tag}.{side}.url 非法：{url!r}")
                continue
            if not valid_date(src.get("checked")):
                errs.append(f"{tag}.{side}.checked 不是合法日期")
            doms = [str(x).lower() for x in (cards[st].get("official_domains") or [])]
            if not domain_ok(url, doms):
                errs.append(f"{tag}.{side}.url 域名不属于 {st} 名片：{url}")
                continue
            rec = fetch(url, cache_dir=fetch_cache)
            fetches.append({"url": url, "status": rec.get("status"),
                            "error": rec.get("error"), "role": side, "state": st})
            if rec.get("status") != 200:
                errs.append(f"{tag}.{side}.url 不可访问（{rec.get('status')}）：{url}")
                continue
            body = rec.get("text") or ""
            if not anchor or anchor.lower() not in body.lower():
                errs.append(f"{tag}.{side}.anchor 未出现在页面正文：{url}")
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default="", help="页面缓存目录")
    ap.add_argument("--json", default="", help="把报告写入该 JSON 文件")
    a = ap.parse_args()
    errs, warns, fetches = [], [], []
    if not os.path.isdir(STATES_DIR):
        print(f"缺目录：{STATES_DIR}")
        return 1
    files = sorted(f for f in os.listdir(STATES_DIR) if f.endswith(".yaml"))
    codes = []
    for fn in files:
        code = fn[:-5]
        card, perr = load_card(os.path.join(STATES_DIR, fn))
        if perr:
            errs.append(f"[{code}] {perr}")
            continue
        ver = card.get("schema_version")
        rule = RULES.get(ver)
        if rule is None:
            errs.append(f"[{code}] 未知 schema_version {ver!r}，规则集仅含 {sorted(RULES)}")
            continue
        codes.append(card.get("code"))
        rule(card, code, errs, warns, a.cache, fetches)
    missing = [c for c in STATE_CODES if c not in codes]
    if missing:
        errs.append(f"缺少辖区名片：{missing}")
    extra = [c for c in codes if c not in STATE_CODES]
    if extra:
        errs.append(f"存在非 51 辖区名片：{extra}")
    check_interstate(errs, warns, a.cache, fetches)
    if a.json:
        json.dump({"errors": errs, "warnings": warns, "fetches": fetches},
                  open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for w in warns:
        print("WARN", w)
    for e in errs:
        print("ERROR", e)
    fails = [f for f in fetches if f.get("status") != 200]
    print(f"\n名片 {len(codes)}/51 | 错误 {len(errs)} | 警告 {len(warns)} | "
          f"抓取 {len(fetches)} 失败 {len(fails)}")
    print("VERIFY FAILED" if errs else "VERIFY OK")
    return 1 if errs else 0
if __name__ == "__main__":
    sys.exit(main())
