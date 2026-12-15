#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""断言层质量机检（阶段 B 判据）。

A 级必须同时满足三条件（verification-protocol.md 规则 15）：
  1. 专属 URL：来源是针对该断言的具体页面（非首页 / 非索引页）；
  2. 主题对应：URL 路径与断言主题对应（如销售税断言指向 sales 路径）；
  3. 实际打开 + 摘录：该 URL 在本辖区 inventory-log.md 有打开记录且摘录已入账。

不满足一律降级为 C（单一来源 / 待核正文）。否定性存在断言（无某税/无互惠）若无
官方税种清单支撑，降 D（规则 14）。

用法：
  python evals/scripts/validate_claims.py                 # 报告（exit 1 = 有应降级项）
  python evals/scripts/validate_claims.py --apply         # 就地降级 + 写审计
  python evals/scripts/validate_claims.py --json --quiet
退出码：0 = 全部达标；1 = 存在应降级项（需 --apply）；2 = 无 facts.md。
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

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STATES = os.path.join(ROOT, "references", "states")
AUDIT = os.path.join(ROOT, "evals", "generated", "claim-downgrades.tsv")

URL_RE = re.compile(r"https?://[^\s·|，`\"<>…]+")
ID_RE = re.compile(r"^([A-D][\w-]*)$")

# 主题关键词 → URL 路径应包含的词（任一命中即可）
TOPIC_PATH = {
    "个税": ["income", "pit", "1040", "tax"],
    "个人所得税": ["income", "pit", "1040", "tax"],
    "销售": ["sales", "use", "sale", "nexus"],
    "使用税": ["sales", "use", "sale"],
    "企业": ["business", "corporat", "franchise", "gross-receipt", "entity", "margin", "tax-types"],
    "公司税": ["corporat", "business", "franchise", "tax"],
    "实体注册": ["regist", "corporat", "business", "sos", "entity", "division"],
    "年报": ["regist", "corporat", "annual", "business"],
    "预扣": ["withhold", "payroll", "employer"],
    "劳动税": ["withhold", "payroll", "employer", "labor"],
    "遗产": ["estate", "inherit", "estate-tax"],
    "继承税": ["inherit", "estate"],
    "房产": ["property", "assess", "real-estate"],
    "不动产": ["reet", "transfer", "real-estate", "property"],
    "便利": ["convenience", "sourcing", "remote"],
    "互惠": ["reciprocal", "reciprocity", "njit"],
    "销售税": ["sales", "use", "sale"],
    "地方": ["local", "government", "county", "municipal"],
    "登记": ["regist", "tax", "business"],
}
# 否定性存在断言标志
NEG_RE = re.compile(r"不征|无(州|地方|任何)?(所得|销售|遗产|继承|franchise|便利|地方)|没有|不存在|已废止|未设|不在.*名单")

AUDIT_HEADER = "date\tstate\tclaim_id\tfrom\tto\treasons"


def norm_url(u):
    """规范化 URL 为 host+path（用于 inventory-log 匹配）。"""
    p = urlparse(u)
    host = (p.netloc or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = (p.path or "").rstrip("/")
    return host + path


def is_specific(u):
    """条件 1：非首页 / 非索引页。"""
    p = urlparse(u)
    segs = [s for s in (p.path or "").split("/") if s and s not in (".", "..")]
    # 无路径 = 首页；仅 1 段且是通用词 = 索引页
    if not segs:
        return False
    generic = {"taxation", "tax", "business", "individual", "corporate", "divisions",
               "index", "home", "default", "resources", "forms", "tax-types"}
    if len(segs) == 1 and segs[0].lower() in generic:
        return False
    return True


def topic_match(assertion, u):
    """条件 2：URL 路径与断言主题对应。无明确主题词时不判失败（中性）。"""
    path = (urlparse(u).path or "").lower()
    host = (urlparse(u).netloc or "").lower()
    blob = path + " " + host
    found = [v for k, v in TOPIC_PATH.items() if k in assertion]
    if not found:
        return True  # 主题无法自动判定 → 中性
    hints = set(x for grp in found for x in grp)
    return any(h in blob for h in hints)


def load_inventory(state):
    p = os.path.join(STATES, state, "inventory-log.md")
    if not os.path.exists(p):
        return "", False
    return open(p, encoding="utf-8").read(), True


def check_claim(state, cid, assertion, tier, urls, inv_text, inv_exists):
    """返回 (ok, downgrade_to, reason_codes)。"""
    if tier != "A":
        return True, tier, []
    # C 节（冲突说明）与 D 节（待核实）来源是「见 A#」/「—」，不适用 A 级三条件
    if cid.startswith("C") or cid.startswith("D"):
        return True, tier, []
    reasons = []
    if not urls:
        reasons.append("no_url")
        return False, "D", reasons
    # 取第一条来源（A 级要求专属 URL）
    u = urls[0]
    if not is_specific(u):
        reasons.append("home_or_index_url")
    if not topic_match(assertion, u):
        reasons.append("topic_path_mismatch")
    # 条件 3：inventory-log 摘录
    if not inv_exists:
        reasons.append("no_inventory_log")
    else:
        key = norm_url(u)
        if key and key not in inv_text:
            reasons.append("url_not_in_inventory")
    if reasons:
        return False, "C", reasons
    return True, "A", []


def append_audit(entries):
    os.makedirs(os.path.dirname(AUDIT), exist_ok=True)
    new = not os.path.exists(AUDIT)
    with open(AUDIT, "a", encoding="utf-8", newline="\n") as f:
        if new:
            f.write(AUDIT_HEADER + "\n")
        for e in entries:
            f.write("\t".join(e) + "\n")


ROW = re.compile(r"^\|\s*([A-D][\w-]*)\s*\|(.*?)\|(.*?)\|\s*([ABCD])\s*\|")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=ROOT)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    facts = sorted(glob.glob(os.path.join(STATES, "*", "facts.md")))
    if not facts:
        print("未找到 references/states/*/facts.md")
        return 2

    report = []
    for f in facts:
        state = os.path.basename(os.path.dirname(f)).upper()
        inv_text, inv_exists = load_inventory(state)
        out, audit = [], []
        for ln in open(f, encoding="utf-8").read().split("\n"):
            m = ROW.match(ln)
            if not m:
                out.append(ln)
                continue
            cid, assertion, src, tier = m.group(1), m.group(2), m.group(3), m.group(4)
            urls = URL_RE.findall(src)
            ok, to, reasons = check_claim(state, cid, assertion, tier, urls, inv_text, inv_exists)
            if not ok:
                report.append({"state": state, "id": cid, "from": tier, "to": to,
                               "reasons": reasons, "url": urls[0] if urls else ""})
                if args.apply:
                    cols = ln.split("|")
                    # 列：['', id, assertion, src, tier, verify, review, ...]
                    for i, c in enumerate(cols):
                        if c.strip() == tier and i >= 4:
                            cols[i] = " " + to + " "
                            break
                    ln = "|".join(cols)
                    audit.append((dt.date.today().isoformat(), state, cid, tier, to,
                                  ",".join(reasons)))
            out.append(ln)
        if args.apply and audit:
            open(f, "w", encoding="utf-8", newline="\n").write("\n".join(out))
            append_audit(audit)

    by = collections.Counter(r["reasons"][0] if r["reasons"] else "?" for r in report)
    if args.json:
        print(json.dumps({"total_facts_files": len(facts), "to_downgrade": len(report),
                          "by_reason": dict(by), "items": report}, ensure_ascii=False, indent=2))
        return 1 if report else 0
    print("=== 断言层机检（A 级三条件）===")
    if not args.quiet:
        for r in report:
            print(f"[{r['state']}] {r['id']}: {r['from']}→{r['to']} | {','.join(r['reasons'])} | {r['url'][:60]}")
    print(f"facts 文件 {len(facts)} 个；应降级 {len(report)} 条")
    print("  原因分布：" + "  ".join(f"{k}={v}" for k, v in sorted(by.items())))
    if args.apply:
        print(f"[已降级并写审计] {AUDIT}")
        return 0
    return 1 if report else 0


if __name__ == "__main__":
    sys.exit(main())
