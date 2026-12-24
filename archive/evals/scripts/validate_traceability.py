#!/usr/bin/env python3
"""validate_traceability.py [--quiet]

主题文件可追溯：full/basic 州的 .md 主题文件里，事实性语句必须带断言 ID 〔A1〕/〔B1〕。
允许无 ID 的行：标题(#)、表格分隔、frontmatter、官方入口表(URL 行)、
检索关键词区、纯导航/说明行、含“见 facts.md”“按税年现查”的指引行。
判定：正文中含有事实信号词（is/are/impose/征/有/无/税率为/门槛/要求）且无 〔ID〕 -> FAIL。
"""
import os
import sys
import re
import io
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

SKIP_FILES = {"facts.md", "inventory-log.md", "catalog.md", "sources.md", "pack-data.yaml"}
FACT_SIGNAL = re.compile(
    r"\b(is|are|impose|requires|must|levies|rates?|threshold|filed|due)\b|"
    r"征|征收|税率|门槛|起征|申报|要求|必须|有(州|地方|个人|公司)|无(州|地方|个人|公司)"
)
ID_RE = re.compile(r"〔[AB][\w-]*〕")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    reg = E.load_registry()
    fails = []
    checked = 0
    for j in reg["jurisdictions"]:
        if j.get("coverage") not in ("full", "basic"):
            continue
        st = j["code"]
        sdir = os.path.join(E.BASE, "references", "states", st.lower())
        if not os.path.isdir(sdir):
            continue
        for fn in sorted(os.listdir(sdir)):
            if not fn.endswith(".md") or fn in SKIP_FILES:
                continue
            p = os.path.join(sdir, fn)
            in_fm = False
            for lineno, ln in enumerate(io.open(p, encoding="utf-8"), 1):
                s = ln.strip()
                if lineno == 1 and s == "---":
                    in_fm = True
                    continue
                if in_fm:
                    if s == "---":
                        in_fm = False
                    continue
                if not s or s.startswith("#") or s.startswith("|") or s.startswith(">"):
                    continue
                if s.startswith("- [") or s.startswith("http"):
                    continue
                if "见 facts.md" in s or "按税年现查" in s or "现查" in s:
                    continue
                if ID_RE.search(s):
                    continue
                if FACT_SIGNAL.search(s):
                    checked += 1
                    fails.append(f"{st}/{fn}:{lineno} 事实句无断言ID: {s[:70]}")

    if a.json:
        import json as J
        print(J.dumps({"ok": not fails, "fails": fails, "checked": checked}, ensure_ascii=False))
    else:
        print("=== 主题文件可追溯（validate_traceability）===")
        print(f"检查事实句 {checked} 条")
        if fails:
            print(f"FAIL {len(fails)} 条无断言ID：")
            for x in fails[:80]:
                print("  -", x)
            if len(fails) > 80:
                print(f"  ... 另 {len(fails)-80} 条")
        else:
            print("PASS 全部事实句带断言ID")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
