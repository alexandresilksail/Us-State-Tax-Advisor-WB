#!/usr/bin/env python3
"""gen_registry_stats.py [--check]

从注册表生成覆盖统计，供 SKILL.md / README 引用，消除手写数字。
输出 evals/generated/registry-stats.md（含 full/basic/none 数量、总辖区数）。
--check 模式下比对 SKILL.md/README 中的 stats 标记块是否与生成值一致。
"""
import os
import sys
import io
import re
import argparse
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

BEGIN = "<!-- REGISTRY-STATS:BEGIN -->"
END = "<!-- REGISTRY-STATS:END -->"


def build_block(reg):
    c = Counter(j.get("coverage") for j in reg["jurisdictions"])
    total = len(reg["jurisdictions"])
    lines = [
        BEGIN,
        f"覆盖统计（由 `evals/scripts/gen_registry_stats.py` 从注册表生成，勿手写）："
        f"**{total} 个辖区 = {c.get('full',0)} full / {c.get('basic',0)} basic / {c.get('none',0)} none**。",
        END,
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()

    reg = E.load_registry()
    block = build_block(reg)
    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "registry-stats.md")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(block + "\n")

    if not a.check:
        print("generated", os.path.relpath(out, E.BASE))
        print(block)
        return 0

    # check 模式：SKILL.md/README 若含标记块则比对；未加标记块不算失败（兼容过渡期）
    bad = []
    for fn in ("SKILL.md", "README.md"):
        p = os.path.join(E.BASE, fn)
        if not os.path.exists(p):
            continue
        txt = io.open(p, encoding="utf-8").read()
        if BEGIN in txt and END in txt:
            existing = txt[txt.index(BEGIN): txt.index(END) + len(END)]
            if existing.strip() != block.strip():
                bad.append(fn)
    if bad:
        print("FAIL stats 标记块过期：", ", ".join(bad))
        return 1
    print("PASS registry-stats 一致")
    return 0


if __name__ == "__main__":
    sys.exit(main())
