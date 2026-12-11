#!/usr/bin/env python3
"""Machine-checkable coverage-label validator (multi-state, tiered catalog).

Reads every references/catalogs/<state>.md table, and for each row labelled
专题级 checks OBJECTIVE conditions against the referenced <state>/*.md files:

  (a) referenced files exist (state directory derived from the file column,
      e.g. `ny/xxx.md` -> references/ny/)
  (b) the file(s) contain >=2 verified deep links (https:// count across file)
  (c) the file contains both a "已知易错点" and a "第二来源"/"交叉核对" section
  (d) a core keyword of the topic appears >=2 times in the file

The state directory is NEVER hardcoded: it is derived per-row from the path in
the "文件" column, so adding a new state requires no script change.

Rows failing any condition are reported FAIL and should be relabelled 导航级.
Exit code 0 if all 专题级 rows pass, 1 otherwise. Print-only by default.

Usage: python evals/validate_catalog.py
"""
import re, sys, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REFS = os.path.join(ROOT, "references")
CATALOGS = os.path.join(REFS, "catalogs")

ROW = re.compile(r"^\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(专题级|导航级|未覆盖)(.*?)\|\s*$")
FILE_REF = re.compile(r"\b([a-z]{2,3})/([\w-]+\.md)")   # derive state dir from `ny/xxx.md`

STOP_ZH = {"的", "与", "和", "或", "含", "及其他", "相关", "区分", "申报", "要求", "服务", "主题"}

def core_terms(topic):
    """Extract substantive search terms: long EN words (>=2) and ZH bigrams (>=2 chars)."""
    topic = re.sub(r"\*\*", "", topic)
    en = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9.\-]{2,}", topic) if len(w) >= 3]
    zh_run = re.findall(r"[\u4e00-\u9fa5]{2,}", topic)
    zh = []
    for run in zh_run:
        if run not in STOP_ZH and len(run) >= 2:
            zh.append(run)
        for i in range(len(run) - 1):
            bg = run[i:i+2]
            if bg not in STOP_ZH:
                zh.append(bg)
    return en + zh

def check(topic, files_field):
    """Topic-level evidence: ANY referenced file must satisfy a/b/c AND substantive coverage (d).
    d = sum of distinct-term hits (capped per term at 2) >= 2."""
    refs = FILE_REF.findall(files_field)   # [(state, filename), ...]
    if not refs:
        return False, "no <state>/file.md referenced"
    terms = core_terms(topic)
    reasons = []
    any_file_pass = False
    for state, fn in refs:
        p = os.path.join(REFS, state, fn)
        if not os.path.exists(p):
            reasons.append(f"missing file {state}/{fn}")
            continue
        s = open(p, encoding="utf-8").read()
        low = s.lower()
        links = len(re.findall(r"https://", s))
        has_pit = "已知易错点" in s
        has_src = ("第二来源" in s) or ("交叉核对" in s)
        hits = 0
        matched = []
        for t in terms:
            c = len(re.findall(re.escape(t), low))
            if c:
                hits += min(c, 2)
                matched.append(f"{t}x{c}")
        a_ok = links >= 2
        d_ok = hits >= 2
        file_ok = a_ok and has_pit and has_src and d_ok
        if file_ok:
            any_file_pass = True
        reasons.append(f"{state}/{fn}: links={links} 易错点={has_pit} 第二来源={has_src} 命中分={hits}[{','.join(matched[:6])}] {'PASS' if file_ok else 'FAIL'}")
    return any_file_pass, "; ".join(reasons)

def main():
    cat_files = sorted(glob.glob(os.path.join(CATALOGS, "*.md")))
    if not cat_files:
        print("NO catalog partition files found in references/catalogs/")
        return 1
    tp = fail = 0
    print("=== 专题级机检结果（遍历所有 catalog 分区）===")
    for cat in cat_files:
        print(f"\n--- 分区: {os.path.basename(cat)} ---")
        lines = open(cat, encoding="utf-8").read().split("\n")
        for ln in lines:
            m = ROW.match(ln)
            if not m or m.group(4) != "专题级":
                continue
            topic, files = m.group(1), m.group(3)
            ok, why = check(topic, files)
            tp += 1
            if not ok:
                fail += 1
                print(f"[FAIL] {topic[:42]:<42} | {why}")
    print(f"\n专题级总数={tp} 未达标={fail} 达标={tp-fail}")
    return 1 if fail else 0

if __name__ == "__main__":
    sys.exit(main())
