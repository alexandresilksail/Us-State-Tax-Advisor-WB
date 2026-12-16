#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""写死数值扫描器（质量门槛脚本）

用途：找出 references/ 与 SKILL.md 中不应"写死"的数值——税率、起征额、免税额、
罚款金额、金额上限、法定截止日。这些数值会随税年变化，必须改为"按税年现查"并
只允许存放在各州的 facts.md 与本州 inventory-log.md。

豁免：
  - 文件名 facts.md / inventory-log.md（数值唯一合法栖息地）
  - 访问日期 / 检索日期（YYYY-MM-DD、YYYY年M月D日）
  - 表单编号、法条编号、法案编号（CHAR500、IT-201、ESSB 6346、7-A 等）
  - 税年、年份（2025、2026）
  - evals/ 下的测试用例（允许出现期望值）
  - archive/ 下的历史存档

用法：
  python evals/scripts/scan_hardcoded.py [--root .] [--json]

退出码：0 = 干净；1 = 有命中（可用于 CI 门禁）
"""
import argparse
import json
import os
import re
import sys

EXEMPT_FILENAMES = {"facts.md", "inventory-log.md",
                    "pack-data.yaml",  # 阶段 B：每州 pack-data.yaml 是 facts B 类数值的唯一数据源
                    "sstvd.yaml"}  # 阶段 C：跨州层 SSTVD 官方项目规则参数（回溯期/期限）的唯一数据源
EXEMPT_DIRS = {"archive", "evals", ".git", "__pycache__"}

# --- 1) 税率 / 百分比 -------------------------------------------------------
RE_PCT = re.compile(r"(?<![\w.])(\d{1,2}(?:\.\d{1,4})?)\s*[%％]")
# 允许："100%"、"0%"（表述完整性，不承载政策参数）
PCT_OK = {"0", "0.0", "100", "100.0"}

# --- 2) 金额 -----------------------------------------------------------------
RE_USD = re.compile(r"\$\s?\d[\d,]*(?:\.\d+)?(?:\s*(?:million|billion|thousand|M|B|K))?", re.I)
RE_CNY = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?\s*(?:万美元|亿美元|美元|美金|万元)")

# --- 3) 法定截止日 / 期限 -----------------------------------------------------
RE_DATE_CN = re.compile(r"(?:1[0-2]|0?[1-9])\s*月\s*(?:3[01]|[12]\d|0?[1-9])\s*日")
RE_DATE_EN = re.compile(
    r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)"
    r"\s+(?:3[01]|[12]\d|[1-9])(?:st|nd|rd|th)?\b",
    re.I,
)
# "12 月 31 日" / "4/15" / "April 15" 之类；排除访问日期 2026-12-11
RE_DATE_NUM = re.compile(r"(?<![\d-])(?:1[0-2]|0?[1-9])[/](?:3[01]|[12]\d|0?[1-9])(?![\d-])")

# --- 4) 金额型阈值（无 $ 符号，如 "70 万美元"、"200 万"） ----------------------
RE_THRESHOLD_WAN = re.compile(r"(?<![\w.])\d[\d,]*(?:\.\d+)?\s*万(?:美元|美金)?(?![\w])")


def _is_access_date(line: str, start: int) -> bool:
    """判断命中是否为"本次访问/检索日期"上下文（合法，不算写死数值）。"""
    ctx = line[max(0, start - 30): start + 30]
    for kw in ("访问", "检索", "核实", "更新于", "更新 ", "截至", "as of", "Accessed", "accessed",
               "Last updated", "last updated", "版本", "签订", "签署", "生效", "通过", "颁布", "发布"):
        if kw in ctx:
            return True
    return False


def _is_inside_url(line: str, start: int) -> bool:
    """URL 路径片段中的数字（如 /2026/10/27/）不是法定截止日。"""
    seg = line[:start]
    idx = max(seg.rfind("https://"), seg.rfind("http://"))
    if idx == -1:
        return False
    return not any(ch.isspace() for ch in seg[idx:start])


def _is_form_or_statute(tok: str, line: str, start: int) -> bool:
    """表单号 / 法条号 / 法案号 / 章节号：不属于政策数值。"""
    # 紧邻的字母数字混合标识
    m = re.match(r"[A-Za-z]*", line[start:start + 12])
    if m and m.group(0):
        return True
    ctx = line[max(0, start - 8): start + 12]
    if re.search(r"(?:§|Sec\.|Section|Article|Act|Ch\.|Chapter|ESSB|ESHB|SHB|HB|SB|AB|HJRCA|SC|TB|TSB|P\.L\.|IRC)\s*$",
                 line[max(0, start - 14): start], re.I):
        return True
    # 形如 7-A / 3-5 的章节编号
    if re.fullmatch(r"\d{1,2}-[0-9A-Z]{1,3}", ctx.strip()):
        return True
    return False


def scan_text(path: str, rel: str):
    hits = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for lineno, line in enumerate(f, 1):
            stripped = line.strip()
            if not stripped or stripped.startswith("<!--"):
                continue
            for kind, rx in (
                ("pct", RE_PCT),
                ("usd", RE_USD),
                ("cny", RE_CNY),
                ("wan", RE_THRESHOLD_WAN),
                ("date", RE_DATE_CN),
                ("date", RE_DATE_EN),
                ("date", RE_DATE_NUM),
            ):
                for m in rx.finditer(line):
                    tok = m.group(0)
                    if _is_inside_url(line, m.start()):
                        continue
                    if kind == "pct":
                        num = tok.replace("%", "").replace("％", "").strip()
                        if num in PCT_OK:
                            continue
                    if kind == "date" and _is_access_date(line, m.start()):
                        continue
                    if kind == "date" and re.search(r"(?:Zone|区|第)\s*$", line[max(0, m.start() - 10): m.start()], re.I):
                        # "Zone 1/2"、"第 1/2 区" 属区域编号，不是截止日
                        continue
                    if kind in ("usd", "wan", "cny") and _is_form_or_statute(tok, line, m.start()):
                        continue
                    if kind == "date" and _is_form_or_statute(tok, line, m.start()):
                        continue
                    hits.append({
                        "file": rel,
                        "line": lineno,
                        "kind": kind,
                        "token": tok,
                        "context": stripped[:160],
                    })
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    root = os.path.abspath(args.root)

    all_hits = []
    scanned = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in EXEMPT_DIRS]
        for fn in sorted(filenames):
            if not fn.endswith((".md", ".yaml")):
                continue
            if fn in EXEMPT_FILENAMES:
                continue
            p = os.path.join(dirpath, fn)
            rel = os.path.relpath(p, root).replace("\\", "/")
            scanned += 1
            all_hits.extend(scan_text(p, rel))

    by_file = {}
    for h in all_hits:
        by_file.setdefault(h["file"], []).append(h)

    if args.json:
        print(json.dumps({"scanned_files": scanned, "total_hits": len(all_hits),
                          "files": by_file}, ensure_ascii=False, indent=2))
    else:
        for rel in sorted(by_file):
            print(f"== {rel}  ({len(by_file[rel])})")
            for h in by_file[rel]:
                print(f"   L{h['line']:<4} [{h['kind']}] {h['token']!r}  |  {h['context']}")
        print(f"\n扫描文件 {scanned} 个；命中 {len(all_hits)} 处；涉及 {len(by_file)} 个文件")
    return 1 if all_hits else 0


if __name__ == "__main__":
    sys.exit(main())
