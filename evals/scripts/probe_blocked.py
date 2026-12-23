#!/usr/bin/env python3
"""probe_blocked.py [--only CODE[,CODE]]

BLOCKED 协议取证（v4 §四）：每个辖区尝试 >=3 个不同的官方 URL（真实深链优先，
来自 facts.md 来源列 + 注册表 agencies/official_domains），逐一记录到
evals/generated/blocked-attempts.tsv。任一 URL 拿到 HTTP200+正文>=120字 -> 可达；
全部失败 -> 按 basic 7 门槛展开写入 blocked.tsv。

判定对象是"程序化取证通道能否拿到官方正文"，即 v4 证据标准
（record_evidence.py 抓取 + 正文哈希）能否在该辖区满足。
"""
import os
import sys
import io
import csv
import re
import time
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

THRESHOLDS = ["1_income_tax", "2_sales_use", "3_business_tax", "4_entity",
              "5_payroll", "6_local", "7_cross_state_fields"]


def urls_for(j):
    st = j["code"]
    out = []
    p = os.path.join(E.BASE, "references", "states", st.lower(), "facts.md")
    if os.path.exists(p):
        for ln in io.open(p, encoding="utf-8"):
            for u in re.findall(r"https?://[^\s|)\]]+", ln):
                u = u.rstrip(".,")
                if u not in out and not E.is_home_or_index(u):
                    out.append(u)
    for ag in (j.get("agencies") or []):
        u = ag.get("url", "")
        if u and not E.is_home_or_index(u) and u not in out:
            out.append(u)
    doms = j.get("official_domains") or []
    if doms:
        u = "https://" + doms[0].replace("www.", "", 1) + "/"
        if u not in out:
            out.append(u)
    return out[:10]


def probe(job):
    st, u = job
    s, last = 0, ""
    for _ in range(2):
        s, f, b, e = E.fetch(u, timeout=14)
        if s == 200:
            return st, u, s, len(E.canonicalize(E.text_of(b))), ""
        last = (e or f"http {s}")[:80]
        time.sleep(0.3)
    return st, u, s, 0, last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None)
    a = ap.parse_args()
    only = set(a.only.split(",")) if a.only else None

    reg = E.load_registry()
    jobs = []
    reg_codes = set()
    for j in reg["jurisdictions"]:
        c = j["code"]
        if only and c not in only:
            continue
        reg_codes.add(c)
        for u in urls_for(j):
            jobs.append((c, u))

    results = []
    with ThreadPoolExecutor(max_workers=14) as ex:
        for f in as_completed([ex.submit(probe, j) for j in jobs]):
            results.append(f.result())
    results.sort()

    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    ap_path = os.path.join(out_dir, "blocked-attempts.tsv")
    with io.open(ap_path, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["state", "url", "http_status", "canonical_len", "reason", "attempted_at"])
        for c, u, s, l, err in results:
            w.writerow([c, u, s, l, err, E.now_iso()])

    reachable, tried = set(), {}
    for c, u, s, l, err in results:
        tried[c] = tried.get(c, 0) + 1
        if s == 200 and l >= 120:
            reachable.add(c)
    blocked = sorted(reg_codes - reachable)

    bp = os.path.join(out_dir, "blocked.tsv")
    with io.open(bp, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["state", "threshold", "url", "failure_reason", "attempted_at"])
        for c in blocked:
            rows = [(u, s, err) for cc, u, s, l, err in results if cc == c]
            reason = "; ".join(f"{u}={s}({err})" for u, s, err in rows[:3])
            for t in THRESHOLDS:
                for u, s, err in rows[:3]:
                    w.writerow([c, t, u, reason, E.now_iso()])

    print("=== BLOCKED 协议探测（真实深链+重试，v4 §四）===")
    print(f"探测辖区 {len(reg_codes)}；可达 {len(reachable)}；BLOCKED {len(blocked)}")
    print(f"可达：{', '.join(sorted(reachable))}")
    print(f"BLOCKED：{', '.join(blocked)}")
    print(f"尝试记录：{os.path.relpath(ap_path, E.BASE)}")
    print(f"BLOCKED 清单：{os.path.relpath(bp, E.BASE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
