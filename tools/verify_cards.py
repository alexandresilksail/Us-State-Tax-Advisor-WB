# -*- coding: utf-8 -*-
"""v5 名片校验器：字段、枚举、证明（HTTP 200 + anchor + 域名）、否定性、时效、数值、互惠对。

仅用 Python 标准库。用法：
  python tools/verify_cards.py [--cards DIR] [--interstate FILE] [--cache DIR]
                               [--no-cache] [--states NY,CA] [--json]
"""
import argparse
import datetime as dt
import hashlib
import html.parser
import json
import os
import re
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request
import zlib

CODES = {
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL", "GA", "HI", "ID", "IL",
    "IN", "IA", "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE",
    "NV", "NH", "NJ", "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC", "SD",
    "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY",
}
FEDERAL = {"irs.gov", "fincen.gov", "ssa.gov", "dol.gov", "treasury.gov", "cms.gov",
           "commerce.gov", "sba.gov", "uspto.gov", "eeoc.gov", "ftc.gov", "usps.gov",
           "congress.gov", "govinfo.gov", "ecfr.gov", "federalregister.gov"}
ENUMS = {
    "income_tax": {"none", "flat", "graduated", "other"},
    "sales_tax": {"none", "state_only", "state_plus_local", "other"},
    "local_layer": {"none", "county", "city", "district", "mixed", "other"},
    "convenience_rule": {"none", "own", "conditional_reciprocal", "reciprocal", "other"},
    "sst": {"full", "associate", "none"},
}
AGENCY_KEYS = ("tax", "entity", "labor_ui")
FACT_KEYS = ("income_tax", "sales_tax", "business_taxes_index", "local_layer",
             "convenience_rule", "sst")
PROOF_KEYS = ("url", "anchor", "checked")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NUM_RE = re.compile(r"[%$]|(?<!\d)\d(?!\d)")


class _Text(html.parser.HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "iframe", "template"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() in self.SKIP:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag.lower() in self.SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if not self.depth:
            self.parts.append(data)


def canonical(html_text):
    p = _Text()
    try:
        p.feed(html_text)
    except Exception:
        pass
    return re.sub(r"\s+", " ", " ".join(p.parts).replace("\xa0", " ")).strip()


def pdf_text(raw):
    """纯标准库 PDF 正文提取：解压 FlateDecode 流并拼接文本操作符。"""
    out = []
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S):
        try:
            dec = zlib.decompress(m.group(1))
        except Exception:
            dec = m.group(1)
        if b"BT" not in dec and b"Tj" not in dec:
            continue
        parts = []
        for tm in re.finditer(rb"\((?:\\.|[^()\\])*\)|<[0-9A-Fa-f\s]+>", dec):
            s = tm.group(0)
            if s.startswith(b"("):
                s = re.sub(rb"\\([nrtbf()\\])", lambda x: {
                    b"n": b" ", b"r": b" ", b"t": b" ",
                }.get(x.group(1), x.group(1)), s[1:-1])
                parts.append(s.decode("latin-1", "replace"))
            else:
                h = re.sub(rb"\s+", b"", s[1:-1])
                try:
                    parts.append(bytes.fromhex(h.decode()).decode("latin-1", "replace"))
                except Exception:
                    pass
        if parts:
            out.append("".join(parts))
    return re.sub(r"\s+", " ", " ".join(out)).strip()


def parse_flow(s):
    """解析 {k: v, ...} 或 [a, b, ...]；仅支持本项目受限 YAML 子集。"""
    s = s.strip()
    if s.startswith("{") and s.endswith("}"):
        out = {}
        inner = s[1:-1].strip()
        if not inner:
            return out
        for item in re.split(r",\s*(?=[A-Za-z_][A-Za-z0-9_]*\s*:)", inner):
            k, _, v = item.partition(":")
            out[k.strip()] = unquote(v.strip())
        return out
    if s.startswith("[") and s.endswith("]"):
        inner = s[1:-1].strip()
        return [unquote(x.strip()) for x in inner.split(",") if x.strip()] if inner else []
    return unquote(s)


def unquote(s):
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        return s[1:-1]
    if s == "true":
        return True
    if s == "false":
        return False
    if s in ("null", "~"):
        return None
    return s


def parse_yaml(text):
    """受限 YAML 解析：顶层 key / 二级 key / flow map / flow list / 标量。"""
    root = {}
    section = None
    for raw in text.splitlines():
        line = raw.split(" #", 1)[0].rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        s = line.strip()
        if indent == 0:
            k, _, v = s.partition(":")
            k, v = k.strip(), v.strip()
            if v.startswith("{") or v.startswith("["):
                root[k] = parse_flow(v)
                section = None
            elif v == "":
                root[k] = {}
                section = k
            elif re.fullmatch(r"-?\d+", v):
                root[k] = int(v)
                section = None
            else:
                root[k] = unquote(v)
                section = None
        elif indent == 2 and section:
            if s.startswith("- ") and ":" in s:
                k, _, v = s[2:].partition(":")
                item = {k.strip(): parse_flow(v.strip()) if v.strip() else None}
                if not isinstance(root[section], list):
                    root[section] = []
                root[section].append(item)
            elif isinstance(root[section], list) and root[section]:
                k, _, v = s.partition(":")
                root[section][-1][k.strip()] = parse_flow(v.strip()) if v.strip() else None
            else:
                k, _, v = s.partition(":")
                k, v = k.strip(), v.strip()
                root[section][k] = parse_flow(v) if v else None
        elif indent >= 4 and isinstance(root.get(section), list) and root[section]:
            k, _, v = s.partition(":")
            root[section][-1][k.strip()] = parse_flow(v.strip()) if v.strip() else None
    return root


def host_of(url):
    return urllib.parse.urlparse(url).netloc.lower().split(":")[0]


def domain_ok(host, domains):
    d = {x.lower().lstrip(".") for x in domains}
    return any(host == x or host.endswith("." + x) for x in d)


class Fetcher:
    def __init__(self, cache_dir=None, use_cache=True):
        self.cache_dir = cache_dir
        self.use_cache = bool(cache_dir and use_cache)
        if self.cache_dir:
            os.makedirs(self.cache_dir, exist_ok=True)
        self.opener = self._opener()
        self.log = []

    @staticmethod
    def _opener():
        proxy = os.environ.get("EVIDENCE_PROXY", "").strip()
        if proxy.lower() in ("direct", "none"):
            handler = urllib.request.ProxyHandler({})
        elif proxy:
            handler = urllib.request.ProxyHandler({"http": proxy, "https": proxy})
        else:
            handler = urllib.request.ProxyHandler()
        return urllib.request.build_opener(
            handler, urllib.request.HTTPSHandler(context=ssl.create_default_context())
        )

    def get(self, url):
        key = hashlib.sha256(url.encode("utf-8")).hexdigest()[:20]
        cf = os.path.join(self.cache_dir, key + ".json") if self.cache_dir else None
        if cf and self.use_cache and os.path.exists(cf):
            rec = json.load(open(cf, encoding="utf-8"))
        else:
            req = urllib.request.Request(url, headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                              "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9", "Accept-Encoding": "identity",
            })
            try:
                with self.opener.open(req, timeout=30) as r:
                    raw = r.read()
                    text = pdf_text(raw) if raw.lstrip().startswith(b"%PDF") \
                        else canonical(raw.decode("utf-8", "replace"))
                    rec = {"status": r.status, "final_url": r.geturl(),
                           "text": text, "error": None}
            except urllib.error.HTTPError as e:
                rec = {"status": e.code, "final_url": url, "text": "", "error": f"HTTPError {e.code}"}
            except Exception as e:
                rec = {"status": 0, "final_url": url, "text": "",
                       "error": f"{type(e).__name__}: {e}"}
            if cf:
                json.dump(rec, open(cf, "w", encoding="utf-8"), ensure_ascii=False)
        self.log.append({"url": url, "status": rec["status"], "error": rec["error"]})
        return rec


def anchor_ok(anchor, body):
    if not anchor or len(anchor.split()) > 15:
        return False
    return re.sub(r"\s+", " ", anchor.strip()).lower() in body.lower()


def is_home(url):
    path = urllib.parse.urlparse(url).path.rstrip("/")
    return path in ("", "index", "index.html", "index.aspx", "default.aspx")


def check_proof(card, item, label, fetcher, domains, errs, warns, checked_today):
    if not isinstance(item, dict):
        errs.append(f"{label}: 缺字段块")
        return
    for k in PROOF_KEYS:
        if not item.get(k):
            errs.append(f"{label}: 缺 {k}")
    url, anchor, checked = item.get("url", ""), item.get("anchor", ""), item.get("checked", "")
    if checked and not DATE_RE.match(str(checked)):
        errs.append(f"{label}: checked 日期格式错误 {checked}")
    if checked and DATE_RE.match(str(checked)):
        age = (checked_today - dt.date.fromisoformat(checked)).days
        if age > 365:
            warns.append(f"{label}: checked 距今 {age} 天 (>12 个月)")
    if not url or not anchor:
        return
    if is_home(url):
        errs.append(f"{label}: 不接受首页 URL {url}")
    host = host_of(url)
    if not (domain_ok(host, domains) or domain_ok(host, FEDERAL)):
        errs.append(f"{label}: 域名 {host} 不在 official_domains / 联邦白名单")
    if len(anchor.split()) > 15:
        errs.append(f"{label}: anchor 超过 15 词")
    rec = fetcher.get(url)
    if rec["status"] != 200:
        errs.append(f"{label}: HTTP {rec['status']} {rec['error']} {url}")
        return
    if not anchor_ok(anchor, rec["text"]):
        errs.append(f"{label}: anchor 未在正文出现 ({anchor}) @ {url}")


def check_card(path, fetcher, errs, warns, today):
    card = parse_yaml(open(path, encoding="utf-8").read())
    code = card.get("code")
    label = f"[{code}]"
    if card.get("schema_version") != 1:
        errs.append(f"{label}: schema_version 必须为 1")
    if code not in CODES or code != os.path.basename(path)[:-5].upper():
        errs.append(f"{label}: code 非法或与文件名不符")
    for k in ("name_en", "name_zh"):
        if not card.get(k):
            errs.append(f"{label}: 缺 {k}")
    domains = card.get("official_domains")
    if not isinstance(domains, list) or not domains:
        errs.append(f"{label}: official_domains 必须为非空列表")
        domains = []
    agencies = card.get("agencies") or {}
    for k in AGENCY_KEYS:
        item = agencies.get(k)
        if not isinstance(item, dict) or not item.get("name"):
            errs.append(f"{label}: agencies.{k} 缺 name")
        check_proof(card, item, f"{label} agencies.{k}", fetcher, domains, errs, warns, today)
    facts = card.get("facts") or {}
    for k in FACT_KEYS:
        item = facts.get(k)
        if not isinstance(item, dict):
            errs.append(f"{label}: facts.{k} 缺字段块")
            continue
        if k in ENUMS:
            val = item.get("value")
            if val not in ENUMS[k]:
                errs.append(f"{label}: facts.{k}.value 非法枚举 {val}")
            elif val == "none":
                if item.get("negative") is not True:
                    errs.append(f"{label}: facts.{k} 否定判断须 negative: true")
                if not DATE_RE.match(str(item.get("reviewed", ""))):
                    errs.append(f"{label}: facts.{k} 否定判断须 reviewed YYYY-MM-DD")
        check_proof(card, item, f"{label} facts.{k}", fetcher, domains, errs, warns, today)
    for k, item in (card.get("topics") or {}).items():
        check_proof(card, item, f"{label} topics.{k}", fetcher, domains, errs, warns, today)
    # 数值符号检查：剔除 URL 与日期后不得出现 %、$ 或数字
    for ln, line in enumerate(open(path, encoding="utf-8"), 1):
        cleaned = re.sub(r"https?://\S+", "", line)
        cleaned = re.sub(r"\d{4}-\d{2}-\d{2}", "", cleaned)
        cleaned = re.sub(r"schema_version:\s*\d+", "", cleaned)
        if NUM_RE.search(cleaned):
            errs.append(f"{label}: 第 {ln} 行含数值符号 -> {line.strip()[:100]}")
    return card


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards", default="us-state-tax-advisor/references/states")
    ap.add_argument("--interstate", default="us-state-tax-advisor/references/interstate.yaml")
    ap.add_argument("--cache", default="")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--states", default="")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    today = dt.date.today()
    fetcher = Fetcher(a.cache or None, not a.no_cache)
    errs, warns = [], []
    want = set(a.states.split(",")) if a.states else None
    files = sorted(
        os.path.join(a.cards, f) for f in os.listdir(a.cards)
        if f.endswith(".yaml") and (not want or f[:-5].upper() in want)
    )
    cards = {}
    for p in files:
        try:
            cards[os.path.basename(p)[:-5].upper()] = check_card(p, fetcher, errs, warns, today)
        except Exception as e:
            errs.append(f"[{os.path.basename(p)}]: 解析失败 {type(e).__name__}: {e}")
    if not want:
        missing = sorted(CODES - set(cards))
        if missing:
            errs.append(f"缺 {len(missing)} 张名片: {','.join(missing)}")
    if os.path.exists(a.interstate):
        it = parse_yaml(open(a.interstate, encoding="utf-8").read())
        for pair in it.get("pairs", []):
            sts = pair.get("states", [])
            if len(sts) != 2 or any(s not in CODES for s in sts):
                errs.append(f"interstate: states 非法 {sts}")
                continue
            for s in sts:
                if s not in cards:
                    errs.append(f"interstate {sts}: 缺少 {s} 名片")
            for side in ("source_A", "source_B"):
                item = pair.get(side) or {}
                st = sts[0] if side == "source_A" else sts[1]
                dom = cards.get(st, {}).get("official_domains", [])
                check_proof(card=None, item=item, label=f"interstate {sts} {side}",
                            fetcher=fetcher, domains=dom, errs=errs, warns=warns,
                            checked_today=today)
    for w in warns:
        print("WARN", w)
    for e in errs:
        print("FAIL", e)
    print(f"CARDS={len(cards)} ERRORS={len(errs)} WARNINGS={len(warns)} "
          f"FETCHES={len(fetcher.log)} HTTP_FAIL={sum(1 for x in fetcher.log if x['status'] != 200)}")
    if a.json:
        json.dump({"cards": len(cards), "errors": errs, "warnings": warns,
                   "fetches": fetcher.log}, open("verify-report.json", "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
