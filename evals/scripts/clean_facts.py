#!/usr/bin/env python3
"""clean_facts.py [--apply]

阶段 D：按 v4 清理 facts.md——删除所有 C/D 级断言行（证据不足，不得保留），
转入 evals/generated/unproven-<批次>.tsv（不进入运行时）。

A/B 级行原样保留；无 tier 标记但形似断言的行按 C 处理（保守删除）。
不改动 frontmatter 和表格头。
"""
import os
import sys
import io
import re
import csv
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

BATCH = "stage-d"


def tier_of(cols):
    for c in cols:
        if c in ("A", "B", "C", "D"):
            return c
    return None


def clean_file(path, state, rows_out):
    if not os.path.exists(path):
        return 0
    lines = io.open(path, encoding="utf-8").read().split("\n")
    out = []
    removed = 0
    for ln in lines:
        m = re.match(r"^\|\s*([A-D][\w-]*)\s*\|", ln)
        if not m:
            out.append(ln)
            continue
        cid = m.group(1)
        cols = [c.strip() for c in ln.strip().strip("|").split("|")]
        tier = tier_of(cols)
        claim = cols[1] if len(cols) > 1 else ""
        url = next((c for c in cols if c.startswith("http")), "")
        # 删除 C/D 以及无 tier 标记的断言行（id 形如 A# 但 tier 缺失）
        if tier in ("C", "D") or tier is None:
            rows_out.append([state, cid, tier or "UNMARKED", claim[:160], url])
            removed += 1
            continue
        out.append(ln)
    return removed, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--batch", default=BATCH)
    a = ap.parse_args()
    reg = E.load_registry()
    covered = [j["code"] for j in reg["jurisdictions"]
               if j.get("coverage") in ("full", "basic")]
    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    unproven = os.path.join(out_dir, f"unproven-{a.batch}.tsv")
    rows = []
    total = 0
    for st in covered:
        p = os.path.join(E.BASE, "references", "states", st.lower(), "facts.md")
        result = clean_file(p, st, rows)
        if not result:
            continue
        removed, newlines = result
        total += removed
        if a.apply and removed:
            with io.open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write("\n".join(newlines))
    with io.open(unproven, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["state", "claim_id", "tier", "claim", "source_url"])
        w.writerows(rows)
    print(f"删除 C/D/未标记断言: {total} 条（{'已写入' if a.apply else '预演'}）")
    print("unproven 报告:", os.path.relpath(unproven, E.BASE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
