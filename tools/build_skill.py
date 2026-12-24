# -*- coding: utf-8 -*-
"""发布门禁与打包：先跑 verify_cards.py，有任一失败或 BLOCKED 即拒绝打包。

用法：python tools/build_skill.py [--out dist/us-state-tax-advisor-v5.zip]
"""
import argparse
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verify_cards

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PKG = os.path.join(ROOT, "us-state-tax-advisor")
TOOLS = os.path.join(ROOT, "tools")


def blocked_exists():
    p = os.path.join(ROOT, "evals", "blocked.md")
    if not os.path.exists(p):
        return False
    lines = [x.strip() for x in open(p, encoding="utf-8") if x.strip()]
    return any(not x.startswith("#") for x in lines)


def budget_checks():
    errs = []
    def lines(p, limit, label):
        n = sum(1 for _ in open(p, encoding="utf-8"))
        if n > limit:
            errs.append(f"{label} {n} 行 > {limit}")
    lines(os.path.join(PKG, "SKILL.md"), 150, "SKILL.md")
    lines(os.path.join(PKG, "references", "style-guide.md"), 40, "style-guide.md")
    lines(os.path.join(PKG, "references", "workflow", "interstate-guide.md"), 60, "interstate-guide.md")
    sd = os.path.join(PKG, "references", "states")
    for fn in sorted(os.listdir(sd)):
        if fn.endswith(".yaml"):
            lines(os.path.join(sd, fn), 80, fn)
    scripts = [f for f in os.listdir(TOOLS) if f.endswith(".py")]
    total = sum(sum(1 for _ in open(os.path.join(TOOLS, f), encoding="utf-8")) for f in scripts)
    if len(scripts) > 5 or total > 800:
        errs.append(f"tools/ {len(scripts)} 个脚本 / {total} 行超预算")
    cases = os.path.join(ROOT, "evals", "cases.md")
    if os.path.exists(cases):
        n = sum(1 for ln in open(cases, encoding="utf-8") if re_case(ln))
        if n > 40:
            errs.append(f"evals/cases.md {n} 用例 > 40")
    return errs


def re_case(line):
    return bool(__import__("re").match(r"^\s*(?:[-*]|\d+[.)])\s+", line))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "dist", "us-state-tax-advisor-v5.zip"))
    ap.add_argument("--cache", default="", help="可选：已核验页面缓存目录")
    a = ap.parse_args()
    os.chdir(ROOT)
    print("== 名片校验 ==")
    sys.argv = ["verify_cards.py"] + (["--cache", a.cache] if a.cache else [])
    try:
        verify_cards.main()
    except SystemExit as e:
        if e.code:
            sys.exit("BUILD REFUSED: verify_cards.py 未通过")
    if blocked_exists():
        sys.exit("BUILD REFUSED: evals/blocked.md 存在 BLOCKED 记录")
    errs = budget_checks()
    if errs:
        for e in errs:
            print("FAIL", e)
        sys.exit("BUILD REFUSED: 预算超限")
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, dn, fs in os.walk(PKG):
            dn[:] = sorted(d for d in dn if d != "__pycache__")
            for fn in sorted(fs):
                if fn.endswith(".pyc"):
                    continue
                p = os.path.join(dp, fn)
                z.write(p, os.path.relpath(p, ROOT))
    with zipfile.ZipFile(a.out) as z:
        names = z.namelist()
        bad = [n for n in names if n.startswith(("tools/", "archive/", "evals/"))]
        if bad:
            sys.exit(f"BUILD REFUSED: 包内出现禁止目录 {bad[:5]}")
        core = sum(z.getinfo(n).file_size for n in names if "/deep/" not in n)
    print(f"BUILD OK {a.out} files={len(names)} core={core} bytes "
          f"({core/1024:.1f} KB, limit 400 KB)")
    if core > 400 * 1024:
        sys.exit("BUILD REFUSED: 发布包（不含 deep/）超过 400KB")


if __name__ == "__main__":
    main()
