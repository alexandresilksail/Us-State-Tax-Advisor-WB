#!/usr/bin/env python3
"""verify_evidence.py [--quiet]

校验每条断言引用的证据是否充分（不联网，只比对 manifest 与 facts.md）：
  1. A 级断言必须有至少 1 条证据记录
  2. 证据的 state/claim 与断言匹配
  3. 证据 URL 具体（非首页）、域名在官方集内、http_status=200
  4. 正文哈希存在、摘录非空
  5. 抓取时间戳在复核期内（REVIEW_DAYS）
  6. 否定性断言必须 negative=true 且 list_page=true
  7. evidence-manifest.json 无手工篡改（结构校验：每条须含必填字段）

退出码：0 全部通过；1 存在失败项。
"""
import os
import sys
import re
import io
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

REQUIRED = {"id", "state", "claim", "url", "http_status", "fetched_at",
            "body_sha256", "excerpt", "domain"}


def parse_facts(state):
    p = os.path.join(E.BASE, "references", "states", state.lower(), "facts.md")
    if not os.path.exists(p):
        return []
    rows = []
    for ln in io.open(p, encoding="utf-8"):
        m = re.match(r"^\|\s*([AB][\w-]*)\s*\|(.*)$", ln)
        if not m:
            continue
        cid = m.group(1)
        cols = [c.strip() for c in m.group(2).split("|")]
        tier = None
        for c in cols:
            if c in ("A", "B"):
                tier = c
                break
        rows.append((cid, tier))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    reg = E.load_registry()
    official = {}
    for j in reg["jurisdictions"]:
        official[j["code"]] = E.official_domains(reg, j["code"])
    m = E.load_manifest()
    recs = m.get("records", {})

    fails = []
    by_pair = {}
    for rid, r in recs.items():
        by_pair.setdefault((r.get("state"),), None)
        by_pair.setdefault((r.get("state"), r.get("claim")), []).append(r)

    # 结构校验
    for rid, r in recs.items():
        missing = REQUIRED - set(r)
        if missing:
            fails.append(f"{rid}: manifest 缺字段 {sorted(missing)}")
            continue
        if r["http_status"] != 200:
            fails.append(f"{rid}: http_status={r['http_status']}")
        if E.is_home_or_index(r["url"]) and not r.get("list_page"):
            fails.append(f"{rid}: 首页/索引页 URL")
        if not E.domain_in(r["url"], official.get(r["state"], set())):
            fails.append(f"{rid}: 域名非官方 {r['domain']}")
        if not r.get("body_sha256"):
            fails.append(f"{rid}: 缺正文哈希")
        if not r.get("excerpt") or len(r["excerpt"]) < 15:
            fails.append(f"{rid}: 摘录过短/为空")
        if E.age_days(r["fetched_at"]) > E.REVIEW_DAYS:
            fails.append(f"{rid}: 抓取超过复核期 {E.age_days(r['fetched_at'])}天")
        if r.get("negative") and not r.get("list_page"):
            fails.append(f"{rid}: 否定性断言缺官方清单页标记")

    # 覆盖州 A/B 断言必须有证据
    for j in reg["jurisdictions"]:
        st = j["code"]
        if j.get("coverage") not in ("full", "basic"):
            continue
        for cid, tier in parse_facts(st):
            ev = by_pair.get((st, cid), [])
            if not ev:
                fails.append(f"{st}:{cid} [{tier}] 无证据记录")
                continue
            if tier == "A" and not any(not r.get("negative") for r in ev):
                fails.append(f"{st}:{cid} A级断言只有否定性证据")

    if a.json:
        import json as J
        print(J.dumps({"ok": not fails, "fails": fails,
                       "records": len(recs), "manifest": os.path.relpath(E.MANIFEST, E.BASE)},
                      ensure_ascii=False))
    else:
        print("=== 证据充分性校验（verify_evidence）===")
        print(f"证据记录 {len(recs)} 条；manifest={os.path.relpath(E.MANIFEST, E.BASE)}")
        if fails:
            print(f"FAIL {len(fails)} 项：")
            for f in fails[:80]:
                print("  -", f)
            if len(fails) > 80:
                print(f"  ... 另 {len(fails)-80} 项")
        else:
            print("PASS 全部证据记录结构/时效/域名/摘录合规，覆盖州 A/B 断言均有证据")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
