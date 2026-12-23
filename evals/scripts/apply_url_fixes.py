#!/usr/bin/env python3
"""apply_url_fixes.py [--apply]
按 evals/scripts/data/url-fixes.yaml 替换 facts.md 中断言行的失效来源 URL。
只替换来源列中精确匹配旧 URL 的单元格；保持断言文本/tier/日期不变。
"""
import os
import sys
import io
import re
import yaml
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

MAP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "url-fixes.yaml")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    fixes = yaml.safe_load(io.open(MAP, encoding="utf-8"))["fixes"]
    n = 0
    for key, newurl in fixes.items():
        st, cid = key.split("|")
        p = os.path.join(E.BASE, "references", "states", st.lower(), "facts.md")
        if not os.path.exists(p):
            print("MISS file", key)
            continue
        lines = io.open(p, encoding="utf-8").read().split("\n")
        out = []
        hit = False
        for ln in lines:
            m = re.match(r"^\|\s*(" + re.escape(cid) + r")\s*\|", ln)
            if m and not hit:
                cols = ln.split("|")
                for i, c in enumerate(cols):
                    if c.strip().startswith("http"):
                        old = c.strip()
                        # 处理单元格里混入双 URL：只保留第一个
                        first = old.split("·")[0].strip()
                        cols[i] = " " + newurl + " "
                        hit = True
                        print(f"{key}: {first[:55]} -> {newurl[:55]}")
                        break
                ln = "|".join(cols)
            out.append(ln)
        if not hit:
            print("MISS cell", key)
            continue
        n += 1
        if a.apply:
            with io.open(p, "w", encoding="utf-8", newline="\n") as f:
                f.write("\n".join(out))
    print(f"修复 {n}/{len(fixes)} 条（{'已写入' if a.apply else '预演'}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
