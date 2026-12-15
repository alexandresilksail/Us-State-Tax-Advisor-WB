#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""答案静态硬约束校验（只管机器能判的形式，不管语义对错）。

检查项：
  1  七段齐全（结论摘要 / 适用前提 / 分析 / 下一步行动 / 来源 / 核验记录 / 仍需核实）
  2  七段顺序正确
  3  第 5–7 段非空
  4  来源段含 URL
  5  来源段含日期（访问日 / 页面日期）
  6  核验记录含置信度（高 / 中 / 低）
  7  核验记录含来源层级 A/B/C/D
  8  风险边界声明（不构成法律意见 / 不建立执业关系）
  9  数字均有来源标记（% 或 $ 附近须有 URL / 来源 / 核验 / [n]）
 10  笑点：严肃模式命中关键词则零笑点；非严肃模式粗检位置与数量
 11  辖区隔离（**正向来源溯源**）：`--state X` 时，答案中所有引用的域名必须是
      X 的 official_domains、联邦白名单、或 interstate 层文件里出现的域名，
      否则 FAIL。多个辖区用逗号：`--state NY,NJ`。
 12  他州专有制度（**仅 WARN**）：答案出现其他辖区 exclusive_regimes 的整词
      （大小写不敏感）时提示，不判 FAIL。

设计要点：
  - 不做词表黑名单。隔离性靠"来源能不能追溯到目标辖区的白名单"，而不是"有没有
    出现某个词"。这样跨州问题（如 NJ–PA 互惠）不会因为出现他州名词被误杀。
  - 白名单全部来自 `references/jurisdictions.yaml`、`references/federal/agencies.md`、
    `references/interstate/*.md` 的实际 URL，脚本内不写死任何域名。
  - 严肃模式关键词表来自 `references/shared/serious-keywords.txt`（与 style-guide 共用）。

用法：
  python evals/scripts/validate_output.py <answer.md> [--serious] [--state NY[,NJ]]
  python evals/scripts/validate_output.py --self-test

退出码：0 全通过；1 有 FAIL；2 用法错误。
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # skill 根目录
REFS = os.path.join(ROOT, "references")

SECTIONS = ["结论摘要", "适用前提", "分析", "下一步行动", "来源", "核验记录", "仍需核实"]

# 联邦白名单兜底（与 references/federal/agencies.md 一致；文件可解析时以文件为准）
FEDERAL_FALLBACK = ["irs.gov", "fincen.gov", "ssa.gov", "dol.gov", "congress.gov",
                    "govinfo.gov", "treasury.gov", "ftc.gov", "sec.gov", "sba.gov"]

DEFAULT_SERIOUS = ["审计", "罚款", "遗产", "去世", "欺诈", "audit", "penalty", "fraud"]
JOKE_MARKERS = ["哈哈", "笑死", "段子", "梗", "开个玩笑", "joke", "funny", "😂", "🤣", "😅"]

URL_RE = re.compile(r"https?://([^/\s)>\]]+)")
DOMAIN_OK_RE = re.compile(r"^[a-z0-9.-]+$")


# --------------------------------------------------------------------------
# 词表 / 白名单加载
# --------------------------------------------------------------------------
def load_serious_keywords():
    p = os.path.join(REFS, "shared", "serious-keywords.txt")
    if not os.path.exists(p):
        return DEFAULT_SERIOUS, "fallback(内置)"
    kws = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            kws.append(line)
    return (kws, "shared/serious-keywords.txt") if kws else (DEFAULT_SERIOUS, "fallback(空表)")


def _load_yaml(path):
    try:
        import yaml  # noqa
        with open(path, encoding="utf-8") as f:
            return yaml.safe_load(f)
    except Exception:
        return None


def load_registry():
    """返回 {code: {'domains': [...], 'unverified': [...], 'regimes': [...]}}。

    verified 语义（阶段 B）：domain_status 里 verified:false 的域名仍在白名单内，
    但单独记入 unverified——溯源命中它们时只发 WARN，不判 FAIL。
    """
    p = os.path.join(REFS, "jurisdictions.yaml")
    data = _load_yaml(p)
    out = {}
    if not isinstance(data, dict):
        return out
    for j in data.get("jurisdictions") or []:
        code = str(j.get("code", "")).upper()
        domains = [d.lower().strip() for d in (j.get("official_domains") or []) if d]
        unverified = []
        for ds in (j.get("domain_status") or []):
            if isinstance(ds, dict) and ds.get("verified") is False:
                unverified.append(str(ds.get("domain", "")).lower().strip())
        out[code] = {
            "domains": domains,
            "unverified": unverified,
            "regimes": [r for r in (j.get("exclusive_regimes") or []) if r],
            "coverage": j.get("coverage"),
        }
    return out


def load_federal_domains():
    p = os.path.join(REFS, "federal", "agencies.md")
    if not os.path.exists(p):
        return FEDERAL_FALLBACK
    txt = open(p, encoding="utf-8").read()
    doms = set()
    for m in re.finditer(r"`([a-z0-9][a-z0-9.-]*\.(?:gov|com|org))`", txt):
        doms.add(m.group(1).lower())
    for m in URL_RE.finditer(txt):
        d = m.group(1).lower()
        if DOMAIN_OK_RE.match(d):
            doms.add(d)
    return sorted(doms) or FEDERAL_FALLBACK


def load_interstate_domains(registry=None):
    """interstate/ 下出现的域名 —— 但**剔除任何在册辖区的官方域名**。

    这样 interstate 层只能为"非州属"来源（如 SST 协议站、联邦/法院站点）开口子；
    他州官方域名仍须由 `--state X,Y` 显式声明，防止"回答 CA 却引用 NY 官网"被放过。
    """
    d = os.path.join(REFS, "interstate")
    doms = set()
    if not os.path.isdir(d):
        return doms
    for fn in os.listdir(d):
        if not fn.endswith(".md"):
            continue
        txt = open(os.path.join(d, fn), encoding="utf-8").read()
        for m in URL_RE.finditer(txt):
            dom = m.group(1).lower()
            if DOMAIN_OK_RE.match(dom):
                doms.add(dom)
    if registry:
        state_doms = [x for info in registry.values() for x in info.get("domains") or []]
        doms = {d for d in doms if not domain_allowed(d, state_doms)}
    return doms


# --------------------------------------------------------------------------
# 工具
# --------------------------------------------------------------------------
def domain_allowed(dom, allowed):
    dom = dom.lower()
    if dom.startswith("www."):
        dom = dom[4:]
    for a in allowed:
        a = a.lower()
        if a.startswith("www."):
            a = a[4:]
        if dom == a or dom.endswith("." + a):
            return True
    return False


def find_sections(text):
    found = []
    for i, ln in enumerate(text.split("\n")):
        m = re.match(r"^#{1,4}\s*\d*[.、]?\s*(.{0,40})$", ln)
        if not m:
            continue
        head = m.group(1)
        for s in SECTIONS:
            if s in head and s not in [x[0] for x in found]:
                found.append((s, i))
    return found


def cited_domains(text):
    out = []
    for m in URL_RE.finditer(text):
        d = m.group(1).lower().rstrip(".,;:")
        if DOMAIN_OK_RE.match(d):
            out.append(d)
    return out


# --------------------------------------------------------------------------
# 主检查
# --------------------------------------------------------------------------
def check(text, serious=False, states=None, registry=None, verbose_notes=None):
    states = [s.upper() for s in (states or [])]
    registry = registry or {}
    results = []          # (name, PASS/FAIL/WARN, detail)

    def add(name, ok, detail="", level=None):
        results.append((name, level or ("PASS" if ok else "FAIL"), detail))

    lines = text.split("\n")
    secs = find_sections(text)
    sec_names = [s for s, _ in secs]

    add("1 七段齐全", len(secs) == 7 and set(sec_names) == set(SECTIONS), f"found={sec_names}")
    add("2 七段顺序", sec_names == SECTIONS, "" if sec_names == SECTIONS else f"order={sec_names}")

    for idx, s in [(i, n) for n, i in secs if n in ("来源", "核验记录", "仍需核实")]:
        tail = "\n".join(lines[idx + 1: idx + 8])
        add(f"3 {s}非空", len(tail.strip(" -\n|")) > 5)

    src_idx = next((i for n, i in secs if n == "来源"), None)
    if src_idx is not None:
        block = "\n".join(lines[src_idx: src_idx + 14])
        add("4 来源含URL", "http://" in block or "https://" in block)
        add("5 来源含日期", bool(re.search(r"20\d{2}-\d{2}-\d{2}|访问|更新|页面日期", block)))

    ver_idx = next((i for n, i in secs if n == "核验记录"), None)
    if ver_idx is not None:
        block = "\n".join(lines[ver_idx: ver_idx + 14])
        add("6 核验记录含置信度", bool(re.search(r"高|中|低", block)))
        add("7 核验记录含层级A/B/C/D", bool(re.search(r"\b[ABCD]\b|层级", block)))

    add("8 风险边界声明", ("不构成法律" in text) or ("not legal" in text.lower()) or ("执业关系" in text))

    bad = []
    for m in re.finditer(r"\d+(?:\.\d+)?\s*%|\$\s?[\d,]+", text):
        ctx = text[max(0, m.start() - 60): m.end() + 60]
        if not re.search(r"https?://|来源|核验|\[\d\]|source", ctx, re.I):
            bad.append(m.group(0))
    add("9 数字均有来源标记", not bad, f"unsourced={bad[:5]}")

    kws, kws_src = load_serious_keywords()
    auto_serious = [k for k in kws if k.lower() in text.lower()]
    if serious or auto_serious:
        hits = [k for k in JOKE_MARKERS if k.lower() in text.lower()]
        detail = f"serious={'--serious' if serious else '自动'} via={auto_serious[:5]}" if auto_serious else ""
        add("10 严肃模式零笑点", not hits, (detail + f" jokes={hits}").strip())
    else:
        joke_lines = [i for i, ln in enumerate(lines) if any(k.lower() in ln.lower() for k in JOKE_MARKERS)]
        add("10 笑点位置合规(粗检)", len(joke_lines) <= 2, f"joke_lines={joke_lines}")

    # ---- 11 正向来源溯源 -------------------------------------------------
    cited = cited_domains(text)
    if states:
        allowed, unverified, missing = [], [], []
        for st in states:
            info = registry.get(st)
            if not info or not info.get("domains"):
                missing.append(st)
                continue
            allowed.extend(info["domains"])
            unverified.extend(info.get("unverified") or [])
        if missing:
            add("11 辖区来源溯源", True,
                f"WARN: {missing} 未在注册表找到 official_domains，跳过其白名单", level="WARN")
        allowed.extend(load_federal_domains())
        inter = load_interstate_domains(registry)
        allowed.extend(sorted(inter))
        bad_dom = [d for d in cited if not domain_allowed(d, allowed)]
        detail = f"state={'/'.join(states)} cited={sorted(set(cited))[:8]}"
        if bad_dom:
            detail += f" 非本辖区/联邦/interstate 域名={sorted(set(bad_dom))[:6]}"
        add("11 辖区来源溯源", not bad_dom, detail)

        # 11b 未核验域名只给 WARN（阶段 B：domain_status.verified=false）
        hit_unver = sorted({d for d in cited if unverified and domain_allowed(d, unverified)})
        add("11b 域名核验状态", True,
            ("WARN: 引用未核验域名=" + ",".join(hit_unver[:6])) if hit_unver else "全部来源域名已核验",
            level=("WARN" if hit_unver else "PASS"))

        # ---- 12 他州专有制度（仅 WARN） ---------------------------------
        others = []
        for code, info in registry.items():
            if code in states:
                continue
            for r in info.get("regimes") or []:
                pat = r if re.search(r"[\u4e00-\u9fff]", r) else r"\b" + re.escape(r) + r"\b"
                if re.search(pat, text, re.I):
                    others.append(f"{code}:{r}")
        add("12 他州专有制度(仅提示)", True,
            f"hits={others[:6]}" if others else "", level=("WARN" if others else "PASS"))
    else:
        add("11 辖区来源溯源", True, "未指定 --state，跳过（建议对单辖区回答始终加 --state）", level="WARN")
    return results


# --------------------------------------------------------------------------
# 自测
# --------------------------------------------------------------------------
GOOD_BODY = """## 1. 结论摘要
测试结论：按该州规则处理。

## 2. 适用前提
2026 税年，{STATE_NOTE}，单一辖区。

## 3. 分析
机制说明，不含未溯源数值。

## 4. 下一步行动
核对官方页并留存访问记录。

## 5. 来源
| # | 页面 | 机关 | URL | 访问日 |
|---|---|---|---|---|
| 1 | 主入口 | {AGENCY} | {URL1} | 2026-12-11 |
| 2 | 申报页 | {AGENCY} | {URL2} | 2026-12-11 |

## 6. 核验记录
| 结论 | 层级 | 来源1 | 来源2 | 双源 | 交叉核对 | 置信度 |
|---|---|---|---|---|---|---|
| 机制成立 | A | s1 | s2 | 是 | 是 | 高 |

## 7. 仍需核实
- 具体税率与门槛按税年现查。

以上为一般性信息，不构成法律或税务意见，不建立执业关系。
"""


def _fixture(url1, url2, state_note, agency):
    return GOOD_BODY.replace("{URL1}", url1).replace("{URL2}", url2) \
                    .replace("{STATE_NOTE}", state_note).replace("{AGENCY}", agency)


def _has_fail(res):
    return [n for n, s, _ in res if s == "FAIL"]


def _has_warn(res):
    return [n for n, s, _ in res if s == "WARN"]


def self_test():
    registry = load_registry()
    if not registry:
        print("SELF-TEST FAILED: 无法加载 references/jurisdictions.yaml")
        return 1
    ok = True

    # 夹具 1：正确的 NY + NYC 回答（全部来源为 NY 官方域名）应通过
    ny = _fixture("https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm",
                  "https://dos.ny.gov/beneficial-ownership-disclosure-frequently-asked-questions",
                  "非居民，NYC 居民身份已确认", "NY DTF / NY DOS")
    r = check(ny, states=["NY"], registry=registry)
    fails = _has_fail(r)
    print("=== 夹具 1：NY + NYC 正确回答 ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if fails:
        print(f"SELF-TEST FAILED: NY 正确回答不应 FAIL，却 FAIL 于 {fails}")
        ok = False

    # 夹具 2：含 "convenience of employer" 的正确 NJ 回答应通过（不得被词表误杀）
    nj = _fixture("https://www.nj.gov/taxation/",
                  "https://www.nj.gov/treasury/taxation/businesses/payroll/index.shtml",
                  "非居民远程办公，按 NJ 规则适用居民州规则（convenience of employer）", "NJ Division of Taxation")
    nj = nj.replace("## 3. 分析\n机制说明，不含未溯源数值。",
                    "## 3. 分析\nNJ 没有自有的 convenience of employer 规则，P.L.2023 c.125 规定适用居民州规则。")
    r = check(nj, states=["NJ"], registry=registry)
    fails = _has_fail(r)
    print("\n=== 夹具 2：含 convenience of employer 的 NJ 正确回答 ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if fails:
        print(f"SELF-TEST FAILED: NJ 正确回答不应 FAIL，却 FAIL 于 {fails}")
        ok = False

    # 夹具 3：回答 CA 问题却引用 NY 官方域名 -> 必须 FAIL
    ca_bad = _fixture("https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm",
                      "https://ftb.ca.gov/",
                      "加州居民", "CA FTB")
    r = check(ca_bad, states=["CA"], registry=registry)
    fails = _has_fail(r)
    print("\n=== 夹具 3：CA 回答引用 NY 域名 [EXPECTED-FAIL] ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if "11 辖区来源溯源" not in fails:
        print("SELF-TEST FAILED: 引用 NY 域名回答 CA 问题未触发 FAIL")
        ok = False

    # 夹具 4：多辖区回答（NY + NJ 互惠）引用两州官方域名应通过
    cross = _fixture("https://www.tax.ny.gov/pit/file/nonresident-faqs.htm",
                     "https://www.nj.gov/taxation/",
                     "NY 居民与 NJ 雇主（跨州）", "NY DTF / NJ Taxation")
    r = check(cross, states=["NY", "NJ"], registry=registry)
    fails = _has_fail(r)
    print("\n=== 夹具 4：跨州 NY+NJ 回答（应通过） ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if fails:
        print(f"SELF-TEST FAILED: 跨州回答不应 FAIL，却 FAIL 于 {fails}")
        ok = False

    # 夹具 5：他州专有制度仅 WARN（NY 回答提到 NJ 的 Gross Income Tax）
    warn_case = _fixture("https://www.tax.ny.gov/pit/",
                         "https://dos.ny.gov/biennial-statements-business-corporations-and-limited-liability-companies",
                         "纽约居民", "NY DTF / NY DOS")
    warn_case = warn_case.replace("## 3. 分析\n机制说明，不含未溯源数值。",
                                  "## 3. 分析\n对比他州时提到 Gross Income Tax 一词，但来源仍为 NY 官方。")
    r = check(warn_case, states=["NY"], registry=registry)
    fails = _has_fail(r)
    print("\n=== 夹具 5：他州制度名 [EXPECTED-WARN] ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if fails:
        print(f"SELF-TEST FAILED: 他州制度名不应 FAIL，却 FAIL 于 {fails}")
        ok = False
    if "12 他州专有制度(仅提示)" not in _has_warn(r):
        print("SELF-TEST NOTE: 夹具 5 未触发 WARN（关键词措辞可能不同），人工确认")

    # 夹具 6：缺来源 URL 必须 FAIL
    bad = (ny.replace("https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm", "")
             .replace("https://dos.ny.gov/beneficial-ownership-disclosure-frequently-asked-questions", ""))
    r = check(bad, states=["NY"], registry=registry)
    print("\n=== 夹具 6：缺来源 URL [EXPECTED-FAIL] ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if "4 来源含URL" not in _has_fail(r):
        print("SELF-TEST FAILED: 缺 URL 未触发 FAIL")
        ok = False

    # 夹具 7：严肃关键词自动关笑点
    ser = ny.replace("## 4. 下一步行动\n核对官方页并留存访问记录。",
                     "## 4. 下一步行动\n收到审计通知后先核对官方页，哈哈。")
    r = check(ser, states=["NY"], registry=registry)
    print("\n=== 夹具 7：含“审计”+ 笑点 [EXPECTED-FAIL] ===")
    for n, s, d in r:
        print(f"  [{s}] {n} {d}")
    if "10 严肃模式零笑点" not in _has_fail(r):
        print("SELF-TEST FAILED: 严肃模式未拦截笑点")
        ok = False

    print("\nSELF-TEST OK" if ok else "\nSELF-TEST FAILED")
    return 0 if ok else 1


# --------------------------------------------------------------------------
def main():
    args = sys.argv[1:]
    if "--self-test" in args:
        return self_test()

    serious = "--serious" in args
    states = []
    if "--state" in args:
        i = args.index("--state")
        if i + 1 < len(args):
            states = [s.strip() for s in args[i + 1].split(",") if s.strip()]

    files, skip = [], False
    for a in args:
        if skip:
            skip = False
            continue
        if a == "--state":
            skip = True
            continue
        if a.startswith("--"):
            continue
        files.append(a)
    if not files:
        print("Usage: validate_output.py <answer.md> [--serious] [--state NY[,NJ]] | --self-test")
        return 2

    text = "\n".join(open(f, encoding="utf-8").read() for f in files)
    res = check(text, serious=serious, states=states, registry=load_registry())
    failed = 0
    for n, s, d in res:
        print(f"[{s}] {n} {d}")
        if s == "FAIL":
            failed += 1
    print(f"\n{len(res) - failed}/{len(res)} 项通过（FAIL={failed}）")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
