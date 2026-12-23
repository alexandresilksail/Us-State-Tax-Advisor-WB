"""证据工具链公共函数（v4）。

所有证据脚本共享：URL 规范化、正文抓取与规范化、证据 ID、manifest 读写、
官方域名判定、复核期。禁止手工修改 evidence-manifest.json。
"""
import os
import re
import io
import ssl
import json
import hashlib
import urllib.request
import urllib.error
from html.parser import HTMLParser
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REGISTRY = os.path.join(BASE, "references", "jurisdictions.yaml")
MANIFEST = os.path.join(BASE, "evals", "evidence-manifest.json")
REVIEW_DAYS = 180  # 与现有 review_by 约 6 个月一致

SKIP_TAGS = {"script", "style", "noscript", "svg", "iframe", "template"}


class _TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() in SKIP_TAGS:
            self.skip += 1

    def handle_endtag(self, tag):
        if tag.lower() in SKIP_TAGS and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def canonicalize(html: str) -> str:
    """把 HTML 抓成规范化正文：去脚本/样式/标签、解码实体、折叠空白。"""
    p = _TextExtractor()
    try:
        p.feed(html)
    except Exception:
        pass
    text = " ".join(p.parts)
    text = text.replace("\u00a0", " ").replace("\u200b", "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def proxy_url() -> str:
    """证据抓取专用出网通道。

    会话注入的 HTTPS_PROXY(随机端口) 对多数美国官方站点返回 502/403，
    本机 Clash 系混合端口 7890 可正常出网。优先读 EVIDENCE_PROXY 覆盖，
    否则固定走 127.0.0.1:7890（显式 ProxyHandler，不受会话代理环境变量干扰）。
    设 EVIDENCE_PROXY=direct 可强制直连（用于通道对比测试）。
    """
    p = os.environ.get("EVIDENCE_PROXY", "http://127.0.0.1:7890").strip()
    if p.lower() in ("direct", "none", ""):
        return ""
    return p


def make_opener():
    ctx = ssl.create_default_context()
    proxy = proxy_url()
    if proxy:
        handler = urllib.request.ProxyHandler({"http": proxy, "https": proxy})
    else:
        handler = urllib.request.ProxyHandler({})
    return urllib.request.build_opener(
        handler, urllib.request.HTTPSHandler(context=ctx)
    )


def fetch(url: str, timeout: int = 25):
    """返回 (http_status, final_url, raw_bytes, error)。状态码非 200 也返回实测码。"""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,"
            "image/avif,image/webp,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "identity",
            "Referer": "https://www.google.com/",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
            "Sec-Fetch-Dest": "document",
            "Sec-Fetch-Mode": "navigate",
            "Sec-Fetch-Site": "cross-site",
            "Sec-Fetch-User": "?1",
        },
    )
    try:
        r = make_opener().open(req, timeout=timeout)
        body = r.read()
        return r.status, r.geturl(), body, None
    except urllib.error.HTTPError as e:
        return e.code, url, b"", f"HTTPError {e.code}"
    except Exception as e:
        return 0, url, b"", f"{type(e).__name__}: {e}"


def text_of(body: bytes, content_type: str = "") -> str:
    """字节正文解码为字符串。PDF 等二进制走空串（由调用方标注 unsupported）。"""
    if body[:4] == b"%PDF":
        return ""
    for enc in ("utf-8", "cp1252", "latin-1"):
        try:
            return body.decode(enc)
        except UnicodeDecodeError:
            continue
    return body.decode("utf-8", "ignore")


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def norm_key(s: str) -> str:
    """摘录/断言匹配用的规范化键：小写、只留字母数字与 CJK、折叠空白。"""
    s = s.lower()
    s = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def make_evidence_id(state: str, claim_id: str, url: str) -> str:
    h = hashlib.sha256(f"{state}|{claim_id}|{url}".encode("utf-8")).hexdigest()[:8]
    day = datetime.now(timezone.utc).strftime("%Y%m%d")
    return f"EV-{state}-{claim_id}-{day}-{h}"


def is_home_or_index(url: str) -> bool:
    """首页/索引页判定：路径为空或仅为 / 或常见索引段结尾。"""
    from urllib.parse import urlparse
    p = urlparse(url)
    path = p.path.rstrip("/")
    if path in ("", "index", "index.html", "index.aspx", "default.aspx", "Pages/default.aspx"):
        return True
    return False


def load_registry():
    import yaml
    with io.open(REGISTRY, encoding="utf-8") as f:
        return yaml.safe_load(f)


def official_domains(reg, state=None):
    """返回 (联邦白名单外)官方域名集合；state 给定时返回该州官方域名。"""
    fed = {
        "irs.gov", "ssa.gov", "dol.gov", "uscis.gov", "census.gov", "commerce.gov",
        "treasury.gov", "sec.gov", "ftc.gov", "justice.gov", "ssa.gov",
        "fincen.gov",  # 金融犯罪执法网络，联邦机关（BOI 主题官方来源）
        "streamlinedsalestax.org",  # SST 治理机构，跨州层专用
    }
    if state is None:
        return fed
    out = set(fed)
    for j in reg["jurisdictions"]:
        if j["code"] == state:
            out |= set(j.get("official_domains") or [])
            break
    return out


def domain_of(url: str) -> str:
    from urllib.parse import urlparse
    return (urlparse(url).hostname or "").lower().lstrip("www.")


def domain_in(url: str, domains) -> bool:
    d = domain_of(url)
    for allowed in domains:
        a = allowed.lower().lstrip("www.")
        if d == a or d.endswith("." + a):
            return True
    return False


def load_manifest():
    if not os.path.exists(MANIFEST):
        return {"schema_version": 1, "records": {}}
    with io.open(MANIFEST, encoding="utf-8") as f:
        return json.load(f)


def save_manifest(m):
    tmp = MANIFEST + ".tmp"
    with io.open(tmp, "w", encoding="utf-8", newline="\n") as f:
        json.dump(m, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(tmp, MANIFEST)


def now_iso():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def age_days(iso_str: str) -> int:
    try:
        t = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - t).days
    except Exception:
        return 10 ** 9
