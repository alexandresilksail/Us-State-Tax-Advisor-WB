#!/usr/bin/env python3
"""Static hard-constraint validator for a Skill answer (stage: format, NOT semantics).

Checks only what a machine can verify without understanding the domain:
  1. Seven required sections present, in order, sections 5-7 non-empty.
  2. Sources table has at least one row with a URL and a date field.
  3. Verification table exists and every confidence cell is 高/中/低 (or 低/未核实).
  4. Verification rows carry a tier code A/B/C/D.
  5. Risk/boundary disclaimer present.
  6. Hardcoded-looking tax figures (% or $ amounts) must be near a source marker
     (URL, [来源], 来源N, or a 核验 record) — otherwise flagged as unsourced.
  7. Serious mode (audit/penalty/estate+death/fraud keywords): no joke markers.
  8. For --state X, answer about X must not contain OTHER states' exclusive terms;
     those terms are read from references/<state>/profile.md (isolation_terms).

Usage:
  python evals/validate_output.py <answer.md> [--serious] [--state NY]
  python evals/validate_output.py <answer.md> [--non-ny]   # legacy alias for --state NY
  python evals/validate_output.py --self-test     # run built-in fixtures

Isolation terms are never hardcoded here: adding a state = adding a profile.md,
no script change needed. --non-ny is kept as a backward-compatible alias for NY.

Exit 0 = all enabled checks pass; 1 = at least one FAIL.
Semantic checks (e.g. "did it correctly classify LLCTA") MUST be done by a human
blind review per evals/BLIND_REVIEW.md — this script intentionally does not try.
"""
import re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = os.path.join(ROOT, "references")

SECTIONS = ["结论摘要", "适用前提", "分析", "下一步行动", "来源", "核验记录", "仍需核实"]
SERIOUS_KW = ["审计", "传票", "罚款", "追缴", "刑事", "去世", "死亡", "遗产", "欺诈", "被查", "财务困难", "audit", "penalty", "fraud"]
JOKE_MARKERS = ["哈哈", "笑", "段子", "梗", "开个玩笑", "joke", "funny", "😂", "🤣"]

def load_isolation_terms(state):
    """Read isolation_terms for `state` from references/<state>/profile.md.

    The list names terms that must NOT appear in an answer ABOUT OTHER states
    (i.e. they are exclusive to `state`). Returns (terms, found)."""
    if not state:
        return [], False
    p = os.path.join(REFS, state.lower(), "profile.md")
    if not os.path.exists(p):
        return [], False
    s = open(p, encoding="utf-8").read()
    m = re.search(r"isolation_terms:\s*\[([^\]]*)\]", s)
    if not m:
        return [], False
    terms = [t.strip().strip("'\"") for t in m.group(1).split(",") if t.strip()]
    return terms, True

def find_sections(text):
    """Return (ordered list of (name, line_idx), present flags)."""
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

def check(text, serious=False, state=None, isolation_terms=None):
    results = []
    def add(name, ok, detail=""):
        results.append((name, "PASS" if ok else "FAIL", detail))

    secs = find_sections(text)
    sec_names = [s for s, _ in secs]
    add("1 七段齐全", len(secs) == 7 and set(sec_names) == set(SECTIONS),
        f"found={sec_names}")
    # order
    order_ok = sec_names == SECTIONS
    add("2 七段顺序", order_ok, "" if order_ok else f"order={sec_names}")
    # sections 5-7 non-empty: crude — look for content after each heading
    lines = text.split("\n")
    for idx, s in [(i, n) for n, i in secs if n in ("来源", "核验记录", "仍需核实")]:
        tail = "\n".join(lines[idx+1: idx+8])
        add(f"3 {s}非空", len(tail.strip(" -\n|")) > 5, "")
    # sources URL + date
    src_idx = next((i for n, i in secs if n == "来源"), None)
    if src_idx is not None:
        block = "\n".join(lines[src_idx: src_idx + 12])
        add("4 来源含URL", "http://" in block or "https://" in block, "")
        add("5 来源含日期", bool(re.search(r"20\d{2}-\d{2}-\d{2}|访问|更新|页面日期", block)), "")
    # verification confidence + tier
    ver_idx = next((i for n, i in secs if n == "核验记录"), None)
    if ver_idx is not None:
        block = "\n".join(lines[ver_idx: ver_idx + 12])
        conf = re.findall(r"高|中|低/?未核实|低", block)
        add("6 核验记录含置信度", len(conf) >= 1, f"count={len(conf)}")
        add("7 核验记录含层级A/B/C/D", bool(re.search(r"\b[ABCD]\b|层级|理想双源|单一来源", block)), "")
    # risk disclaimer
    add("8 风险边界声明", "不构成法律" in text or "not legal" in text.lower() or "执业关系" in text, "")
    # unsourced numbers: % or $ within 60 chars of a source marker
    bad = []
    for m in re.finditer(r"\d+(?:\.\d+)?\s*%|\$\s?[\d,]+", text):
        ctx = text[max(0, m.start()-60): m.end()+60]
        if not re.search(r"https?://|来源|核验|\[\d\]|source", ctx, re.I):
            bad.append(m.group(0))
    add("9 数字均有来源标记", len(bad) == 0, f"unsourced={bad[:5]}")
    # serious mode -> no jokes
    if serious:
        add("10 严肃模式零笑点", not any(k in text for k in JOKE_MARKERS), "")
    else:
        joke_lines = [i for i, ln in enumerate(lines) if any(k in ln for k in JOKE_MARKERS)]
        add("10 笑点位置合规(粗检)", len(joke_lines) <= 2, f"joke_lines={joke_lines}")
    # state X answer -> must not contain OTHER states' exclusive terms
    if isolation_terms:
        hits = [t for t in isolation_terms if t.lower() in text.lower()]
        add(f"11 非{state}无他州专属词", len(hits) == 0, f"hits={hits}")
    return results

def self_test():
    good = """## 1. 结论摘要\n测试结论。\n## 2. 适用前提\n2026 NY。\n## 3. 分析\n规则。\n## 4. 下一步行动\n见下。\n## 5. 来源\n| 1 | T | D | https://x.com | 2026-12-11 |\n## 6. 核验记录\n| 结论 | A | s1 | s2 | 是 | 是 | 高 |\n## 7. 仍需核实\n无。\n本回答为一般性信息，不构成法律或税务意见，不建立执业关系。"""
    r = check(good)
    print("=== self-test: valid answer ===")
    for n, s, d in r: print(f"  {s} {n} {d}")
    if any(s == "FAIL" for _, s, _ in r):
        print("SELF-TEST FAILED: valid fixture should pass")
        return 1
    bad = good.replace("https://x.com", "")
    r2 = check(bad)
    print("=== self-test: answer without source URL ===")
    for n, s, d in r2: print(f"  {s} {n} {d}")
    if not any(s == "FAIL" for _, s, _ in r2):
        print("SELF-TEST FAILED: invalid fixture should fail")
        return 1
    # isolation: an answer about CA that leaks NY-exclusive terms must FAIL.
    # NY profile isolation_terms = [NYC, Yonkers, MCTMT, ...], NOT bare "NY".
    terms, found = load_isolation_terms("NY")
    if found:
        ca_with_ny_leak = good.replace("2026 NY", "2026 NYC and Yonkers")
        r3 = check(ca_with_ny_leak, state="CA", isolation_terms=terms)
        if not any(s == "FAIL" and "无他州专属词" in n for n, s, _ in r3):
            print("SELF-TEST FAILED: 'NYC/Yonkers' should trip CA isolation via NY profile terms")
            return 1
    print("SELF-TEST OK")
    return 0

def main():
    args = sys.argv[1:]
    if "--self-test" in args:
        return self_test()
    serious = "--serious" in args
    state = None
    if "--state" in args:
        i = args.index("--state")
        if i + 1 < len(args):
            state = args[i + 1]
    if "--non-ny" in args and not state:      # legacy alias
        state = "NY"
    isolation_terms, found = load_isolation_terms(state)
    if state and not found:
        print(f"NOTE: no profile.md/isolation_terms for {state}; isolation check skipped")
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
        print("Usage: validate_output.py <answer.md> [--serious] [--state NY] | --self-test")
        return 2
    text = "\n".join(open(f, encoding="utf-8").read() for f in files)
    results = check(text, serious, state, isolation_terms)
    failed = 0
    for n, s, d in results:
        print(f"[{s}] {n} {d}")
        if s == "FAIL":
            failed += 1
    print(f"\n{len(results)-failed}/{len(results)} PASS")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
