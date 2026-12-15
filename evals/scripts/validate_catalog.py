#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalog 主题标签机检（判据 v4，阶段 B）。

分工（阶段 B）：
  - 覆盖档位（full/basic/none）属**包层**，由 jurisdictions.yaml 登记，本脚本不管。
  - **质量在断言层**评定，由 validate_claims.py 管，本脚本也不管。
  - 本脚本只判一件事：标为「专题级」的行是否**真的有对应专文**——主题标签只表示
    "有无专文"，不再用「独占文件」判据，也不以深链/交叉核对数量凑质量分。

判据 v4（对每行 `专题级` / `导航级`，`未覆盖` 跳过）：
  (a) 引用的文件全部存在；
  (b) 该文件 frontmatter 完整（last_verified/review_by/watch）；
  (c) 该行的每篇引用文件是**专文**（topic 文件），不是 facts/sources/catalog/overview/profile 等索引/骨架文件。

  已废止：深链数量门槛、"第二来源/交叉核对"段落、独占文件、不动点迭代——这些都移到断言层
  （validate_claims.py）与人工盲审，主题标签不再承担质量判定。

用法：
  python evals/scripts/validate_catalog.py
  python evals/scripts/validate_catalog.py --apply     # 把不合格的专题级降为导航级 + 审计
  python evals/scripts/validate_claims.py                # 断言层质量（另一脚本）
退出码：0 = 无应降级项；1 = 有应降级项；2 = 找不到 catalog。
"""
import argparse
import collections
import datetime as dt
import glob
import json
import os
import re
import sys

ROW = re.compile(r"^\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(专题级|导航级|未覆盖)\s*\|")
FILE_REF = re.compile(r"\b([a-z]{2,3})/([\w-]+\.md)")
# 这些是「非专文」：索引/配置/清单类，不能作为主题专文支撑「专题级」
NOT_TOPIC = {"facts.md", "sources.md", "catalog.md", "profile.md", "inventory-log.md",
             "overview.md"}
AUDIT_HEADER = "date\tstate\ttopic\tfrom\tto\treason"


def read_rows(cat):
    rows = []
    for ln_no, ln in enumerate(open(cat, encoding="utf-8").read().split("\n"), 1):
        m = ROW.match(ln)
        if not m:
            continue
        rows.append({"line_no": ln_no, "topic": m.group(1).strip("* "),
                     "agency": m.group(2).strip("* "), "level": m.group(4),
                     "files": FILE_REF.findall(m.group(3))})
    return rows


def has_fm(text):
    if not text.startswith("---\n"):
        return False, ["frontmatter"]
    fm = text.split("---\n", 2)[1]
    missing = [k for k in ("last_verified", "review_by", "watch") if not re.search(rf"^{k}:", fm, re.M)]
    return (not missing), missing


def base_fails(refs, row):
    """专题级的基础条件：文件存在 + frontmatter 完整 + 至少一篇专文。"""
    fails = []
    missing, fm_missing = [], []
    topic_files = []
    for st, fn in row["files"]:
        p = os.path.join(refs, "states", st, fn)
        if not os.path.exists(p):
            missing.append(f"{st}/{fn}")
            continue
        t = open(p, encoding="utf-8").read()
        ok, miss = has_fm(t)
        if not ok:
            fm_missing.append(f"{st}/{fn}:{','.join(miss)}")
        if fn not in NOT_TOPIC:
            topic_files.append(f"{st}/{fn}")
    if not row["files"]:
        fails.append(("no_files", "无文件引用"))
    if missing:
        fails.append(("files_missing", "文件不存在：" + ",".join(missing[:3])))
    if fm_missing:
        fails.append(("no_fm", "frontmatter 不全：" + ";".join(fm_missing[:2])))
    if row["files"] and not topic_files:
        fails.append(("no_topic_file", "引用的都是索引/清单/配置类文件，无主题专文"))
    row["topic_files"] = topic_files
    return fails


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
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--audit", default=None)
    args = ap.parse_args()

    root = os.path.abspath(args.root)
    refs = os.path.join(root, "references")
    audit_path = args.audit or os.path.join(root, "evals", "generated", "catalog-v4-history.tsv")

    cats = sorted(glob.glob(os.path.join(refs, "states", "*", "catalog.md")))
    if not cats:
        print("未找到 references/states/*/catalog.md")
        return 2

    today = dt.date.today().isoformat()
    report, audit = [], []
    for cat in cats:
        state = os.path.basename(os.path.dirname(cat))
        rows = [r for r in read_rows(cat) if r["level"] in ("专题级", "导航级")]
        for r in rows:
            fails = base_fails(refs, r)
            desired = "专题级" if (r["level"] == "专题级" and not fails) else (
                "导航级" if fails else r["level"])
            # 导航级不因"有专文"自动升为专题级（标签只由人工随内容建专文时升）
            if fails and r["level"] == "专题级":
                report.append({"state": state.upper(), "topic": r["topic"],
                               "files": ["/".join(f) for f in r["files"]],
                               "fails": [f[0] for f in fails]})
                audit.append((today, state.upper(), r["topic"], "专题级", "导航级",
                              fails[0][0] if fails else ""))

    if args.apply and audit:
        for st in sorted({a[1] for a in audit}):
            cp = os.path.join(refs, "states", st.lower(), "catalog.md")
            down = {a[2] for a in audit if a[1] == st}
            out = []
            for ln in open(cp, encoding="utf-8").read().split("\n"):
                m = ROW.match(ln)
                if m and m.group(4) == "专题级" and m.group(1).strip("* ") in down:
                    ln = ln.replace("| 专题级 |", "| 导航级 |")
                out.append(ln)
            open(cp, "w", encoding="utf-8", newline="\n").write("\n".join(out))
        append_audit(audit_path, audit)
        print(f"[已降级并写审计] {os.path.relpath(audit_path, root)}：+{len(audit)} 条")

    if args.json:
        print(json.dumps({"catalogs": len(cats), "to_downgrade": len(report),
                          "items": report}, ensure_ascii=False, indent=2))
        return 1 if report else 0

    print("=== catalog 主题标签机检（判据 v4：专文存在 + frontmatter，无独占/深链/交叉核对）===")
    if not args.quiet:
        for r in report:
            print(f"[{r['state']}] {r['topic'][:38]:<38} {','.join(r['fails'])}")
    print(f"catalog {len(cats)} 个；专题级应降级 {len(report)} 项")
    return 1 if report else 0


if __name__ == "__main__":
    sys.exit(main())
