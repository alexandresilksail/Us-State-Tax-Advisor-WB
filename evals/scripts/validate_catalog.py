#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalog 覆盖标签机检（判据 v3，2026-12-11 定稿）。

判据（对该州 catalog 里每一行，`未覆盖` 行跳过）：

  基础条件（与标签无关，任一条不满足即只能是 `导航级`）：
    (a) 引用的文件全部存在（路径相对 `references/`，如 `pa/income-tax.md`）
    (b) 该州 `facts.md` 存在（断言清单是专题级的必要条件）
    (c) 引用文件都有完整 frontmatter：`last_verified` / `review_by` / `watch`
    (d) 引用文件里合计 **≥1 个深链**（排除首页、语言首页、纯锚点）
    (e) 引用文件含"第二来源"或"交叉核对"段

  独占条件（**强制**，`--lenient` 可关闭）：
    (f) 该行至少引用 **1 个只被本行引用的文件**（独占文件）
        —— 防止"多个专题共用同一入口页凑数"。
        为什么按文件而不按 URL：145 个专题级行只挂在 78 个文件上
        （`ny/entity-registration.md` 被 13 行共用），"每个专题独占一个 URL"
        在现有文件结构下不可能满足，按 URL 判会把全部专题打成导航级。

  独占条件与"哪一行是专题级"互相依赖，故用**不动点迭代**求解：
  以当前 `专题级` 行为初始池，反复剔除"没有独占文件"的行，直到稳定。
  结果自洽、可复现，且只减不增（不会自己长回来）。

标签变更**可审计**：
  `--apply` 写标签时把每次变更记进 `evals/generated/label-history.tsv`
  （date / state / topic / from / to / reason / note）。
  只允许把"历史降级原因 ∈ RESTORE_REASONS（deep_links_lt_2）"的行重新升级
  —— 即旧判据"深链<2"在新判据（≥1）下被纠正的行；其他原因不自动升级，
  避免把覆盖标签往上凑。

深链判定（`is_deep_link`）：
  排除 —— 无路径 / 路径为 `/` / 末段为 index|home|default 且无更深路径 /
          首段是语言代码（zh|zh-hans|…）且其后无路径 / 以 `#` 锚点结尾且锚点前无路径
  其余计入深链（含 `/node/826` 这类具体页）。

用法：
  python evals/scripts/validate_catalog.py            # 机检（独占文件强制）
  python evals/scripts/validate_catalog.py --lenient  # 独占文件只报警
  python evals/scripts/validate_catalog.py --apply    # 就地同步标签 + 写审计
  python evals/scripts/validate_catalog.py --json --quiet
退出码：0 = 无应降级项；1 = 存在应降级项（需 --apply）；2 = 找不到 catalog。
"""
import argparse
import collections
import datetime as dt
import glob
import json
import os
import re
import sys
from urllib.parse import urlparse

ROW = re.compile(r"^\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(专题级|导航级|未覆盖)\s*\|")
FILE_REF = re.compile(r"\b([a-z]{2,3})/([\w-]+\.md)")
URL_RE = re.compile(r"https?://[^\s)<>\]|`\"\u4e00-\u9fff\uff00-\uffef\u3000-\u303f]+")

MIN_DEEP_LINKS = 1                       # 判据 (d)
REQUIRE_EXCLUSIVE = True                 # 判据 (f) 默认强制
RESTORE_REASONS = {"deep_links_lt_2"}    # 允许被新判据纠正的历史降级原因

LANG_SEG = {"zh", "zh-hans", "zh-hant", "zh-cn", "zh-tw", "en", "es", "vi", "ko",
            "ru", "ja", "fr", "de", "tl"}
INDEX_LAST = {"index.html", "index.htm", "index.aspx", "index.jsp", "default.aspx",
              "default.html", "home", "home.html", "home.aspx"}

AUDIT_HEADER = "date\tstate\ttopic\tfrom\tto\treason\tnote"


def is_deep_link(url: str) -> bool:
    u = urlparse(url)
    path = (u.path or "").strip()
    if not path or path == "/":
        return False
    segs = [s for s in path.split("/") if s]
    if not segs:
        return False
    if segs[0].lower() in LANG_SEG and len(segs) == 1:
        return False
    if segs[-1].lower() in INDEX_LAST:
        return False
    if segs[-1].lower() in LANG_SEG and len(segs) == 1:
        return False
    return True


def has_fm(text: str):
    if not text.startswith("---\n"):
        return False, ["frontmatter"]
    fm = text.split("---\n", 2)[1]
    missing = [k for k in ("last_verified", "review_by", "watch")
               if not re.search(rf"^{k}:", fm, re.M)]
    return (not missing), missing


def file_urls(text: str):
    return [u for u in URL_RE.findall(text) if is_deep_link(u)]


def read_rows(cat):
    rows = []
    for ln_no, ln in enumerate(open(cat, encoding="utf-8").read().split("\n"), 1):
        m = ROW.match(ln)
        if not m:
            continue
        rows.append({
            "line_no": ln_no,
            "topic": m.group(1).strip("* "),
            "agency": m.group(2).strip("* "),
            "level": m.group(4),
            "files": FILE_REF.findall(m.group(3)),
        })
    return rows


def base_fails(refs, state, row):
    """与标签无关的基础条件。返回 [(code, 说明)]。"""
    fails = []
    urls, missing, fm_missing = set(), [], []
    xcheck = True
    for st, fn in row["files"]:
        p = os.path.join(refs, "states", st, fn)
        if not os.path.exists(p):
            missing.append(f"{st}/{fn}")
            continue
        t = open(p, encoding="utf-8").read()
        urls |= set(file_urls(t))
        ok, miss = has_fm(t)
        if not ok:
            fm_missing.append(f"{st}/{fn}:{','.join(miss)}")
        if ("第二来源" not in t) and ("交叉核对" not in t):
            xcheck = False
    row["deep_links"] = len(urls)

    if not os.path.exists(os.path.join(refs, "states", state, "facts.md")):
        fails.append(("no_facts", "无 facts.md"))
    if not row["files"]:
        fails.append(("no_files", "无文件引用"))
    if missing:
        fails.append(("files_missing", "文件不存在：" + ",".join(missing[:3])))
    if fm_missing:
        fails.append(("no_fm", "frontmatter 不全：" + ";".join(fm_missing[:2])))
    if row["files"] and len(urls) < MIN_DEEP_LINKS:
        fails.append(("no_deep_link", f"深链<{MIN_DEEP_LINKS}（{len(urls)}）"))
    if row["files"] and not xcheck:
        fails.append(("no_cross_check", "缺“第二来源/交叉核对”段"))
    return fails


def settle_pool(pool):
    """不动点：反复剔除没有独占文件的行，直到稳定。"""
    while True:
        counts = collections.Counter()
        for r in pool:
            for f in r["files"]:
                counts[(r["_state"],) + tuple(f)] += 1
        keep = [r for r in pool
                if any(counts[(r["_state"],) + tuple(f)] == 1 for f in r["files"])]
        if len(keep) == len(pool):
            return pool, counts
        pool = keep


def load_audit(path):
    hist = collections.defaultdict(list)
    if not os.path.exists(path):
        return hist
    for ln in open(path, encoding="utf-8").read().split("\n")[1:]:
        parts = ln.split("\t")
        if len(parts) >= 6:
            hist[(parts[1], parts[2])].append(parts[5])
    return hist


def append_audit(path, entries):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    new = not os.path.exists(path)
    with open(path, "a", encoding="utf-8", newline="\n") as f:
        if new:
            f.write(AUDIT_HEADER + "\n")
        for e in entries:
            f.write("\t".join(e) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--apply", action="store_true",
                    help="就地同步标签（降级 + 可审计的恢复），写入 label-history.tsv")
    ap.add_argument("--lenient", action="store_true",
                    help="独占文件只报警不判失败（不推荐）")
    ap.add_argument("--audit", default=None,
                    help="审计文件路径（默认 evals/generated/label-history.tsv）")
    args = ap.parse_args()

    global REQUIRE_EXCLUSIVE
    if args.lenient:
        REQUIRE_EXCLUSIVE = False

    root = os.path.abspath(args.root)
    refs = os.path.join(root, "references")
    audit_path = args.audit or os.path.join(root, "evals", "generated", "label-history.tsv")

    cats = sorted(glob.glob(os.path.join(refs, "states", "*", "catalog.md")))
    if not cats:
        print("未找到 references/states/*/catalog.md")
        return 2

    hist = load_audit(audit_path)
    today = dt.date.today().isoformat()

    per_state, report = {}, []
    for cat in cats:
        state = os.path.basename(os.path.dirname(cat))
        rows = [r for r in read_rows(cat) if r["level"] in ("专题级", "导航级")]
        for r in rows:
            r["_state"] = state
            r["base"] = base_fails(refs, state, r)

        # 候选池 = 当前专题级且基础达标 + 允许恢复的历史降级行且基础达标
        pool = []
        for r in rows:
            if r["base"]:
                continue
            if r["level"] == "专题级":
                pool.append(r)
            elif any(x in RESTORE_REASONS for x in hist.get((state, r["topic"]), [])):
                pool.append(r)

        if REQUIRE_EXCLUSIVE:
            final, counts = settle_pool(pool)
        else:
            final, counts = pool, collections.Counter()

        keep_ids = {id(r) for r in final}
        evals = []
        for r in rows:
            fails = list(r["base"])
            if not fails and REQUIRE_EXCLUSIVE and id(r) not in keep_ids and r["level"] == "专题级":
                fails.append(("no_exclusive_file", "无独占文件（其余行共用同一批文件）"))
            evals.append({
                "state": state, "topic": r["topic"], "level": r["level"],
                "files": ["/".join(f) for f in r["files"]],
                "deep_links": r.get("deep_links", 0),
                "fails": fails,
                "desired": "专题级" if id(r) in keep_ids else "导航级",
            })
        per_state[state] = evals
        report.extend(evals)

    downgrades = [e for e in report if e["level"] == "专题级" and e["desired"] == "导航级"]
    restores = [e for e in report if e["level"] == "导航级" and e["desired"] == "专题级"]

    if args.apply:
        changes = []
        for st in sorted(per_state):
            down = {e["topic"] for e in per_state[st]
                    if e["level"] == "专题级" and e["desired"] == "导航级"}
            up = {e["topic"] for e in per_state[st]
                  if e["level"] == "导航级" and e["desired"] == "专题级"}
            if not (down or up):
                continue
            cp = os.path.join(refs, "states", st, "catalog.md")
            out, hit = [], [0, 0]
            for ln in open(cp, encoding="utf-8").read().split("\n"):
                m = ROW.match(ln)
                if m:
                    topic = m.group(1).strip("* ")
                    if m.group(4) == "专题级" and topic in down:
                        ln = ln.replace("| 专题级 |", "| 导航级 |")
                        hit[0] += 1
                    elif m.group(4) == "导航级" and topic in up:
                        ln = ln.replace("| 导航级 |", "| 专题级 |")
                        hit[1] += 1
                out.append(ln)
            open(cp, "w", encoding="utf-8", newline="\n").write("\n".join(out))
            print(f"[已改] {st.upper()}: 降级 {hit[0]}  恢复 {hit[1]}")
        for e in downgrades:
            code, note = (e["fails"][0] if e["fails"] else ("unknown", ""))
            changes.append((today, e["state"], e["topic"], "专题级", "导航级", code, note))
        for e in restores:
            changes.append((today, e["state"], e["topic"], "导航级", "专题级",
                            "criterion_v3", "独占文件+深链≥1+交叉核对下达标"))
        if changes:
            append_audit(audit_path, changes)
            print(f"[审计] {os.path.relpath(audit_path, root)}：+{len(changes)} 条")

    tp_now = sum(1 for e in report if e["level"] == "专题级")
    tp_after = tp_now - len(downgrades) + len(restores)

    if args.json:
        print(json.dumps({
            "total_rows": len(report), "topic_level_now": tp_now,
            "to_downgrade": len(downgrades), "restorable": len(restores),
            "items": [{**{k: v for k, v in e.items() if k != "fails"},
                       "fails": [f[0] for f in e["fails"]]} for e in report],
        }, ensure_ascii=False, indent=2))
        return 1 if downgrades else 0

    print("=== catalog 标签机检（判据 v3：深链≥%d + 交叉核对 + 独占文件%s）==="
          % (MIN_DEEP_LINKS, "强制" if REQUIRE_EXCLUSIVE else "仅报警"))
    if not args.quiet:
        for st in sorted(per_state):
            print(f"\n--- {st.upper()} ---")
            for e in per_state[st]:
                if e["level"] == "专题级" and e["desired"] == "导航级":
                    print(f"[降级] {e['topic'][:38]:<38} 深链={e['deep_links']} | "
                          f"{'；'.join(f[1] for f in e['fails'])}")
                elif e["level"] == "导航级" and e["desired"] == "专题级":
                    print(f"[恢复] {e['topic'][:38]:<38} 深链={e['deep_links']}")
                elif e["level"] == "专题级":
                    print(f"[保持] {e['topic'][:38]:<38} 深链={e['deep_links']}")
    print(f"\n行数={len(report)}  当前专题级={tp_now}  应降级={len(downgrades)}  "
          f"可恢复={len(restores)}  → 运行后专题级={tp_after}")
    for label, items in (("降级", downgrades), ("恢复", restores)):
        if items:
            by = collections.Counter(e["state"].upper() for e in items)
            print(f"  {label}分布：" + "  ".join(f"{k}={v}" for k, v in sorted(by.items())))
    if downgrades:
        reasons = collections.Counter(e["fails"][0][0] for e in downgrades)
        print("  降级原因：" + "  ".join(f"{k}={v}" for k, v in reasons.most_common()))
    after = collections.Counter()
    for e in report:
        if e["desired"] == "专题级":
            after[e["state"].upper()] += 1
    print("  运行后专题级按州：" + "  ".join(f"{k}={v}" for k, v in sorted(after.items())))
    return 1 if downgrades else 0


if __name__ == "__main__":
    sys.exit(main())
