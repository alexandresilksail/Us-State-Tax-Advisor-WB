#!/usr/bin/env python3
"""check_exit.py —— 网络出口切换后的一键验证（v4 接续前置检查）。

对 27 个 BLOCKED 辖区各取真实官方深链做程序化抓取：
  - 若 >=24 个辖区拿到 HTTP200+正文>=120字 -> 出口可用，PASS，可接续 v4 取证
  - 否则 FAIL，列出仍不可达辖区，提示继续调整出口
不写任何证据，只验证通道。
"""
import os
import sys
import csv
import io
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

BLOCKED = "AR AZ CT DC FL GA ID IL IN KS KY LA ME MO MT ND NE NH NJ OR RI TN UT VA VT WA WI".split()


def probe(code):
    reg = E.load_registry()
    j = next((x for x in reg["jurisdictions"] if x["code"] == code), None)
    if not j:
        return code, 0, "no registry entry"
    p = os.path.join(E.BASE, "references", "states", code.lower(), "facts.md")
    urls = []
    if os.path.exists(p):
        import re
        for ln in io.open(p, encoding="utf-8"):
            for u in re.findall(r"https?://[^\s|)\]]+", ln):
                u = u.rstrip(".,")
                if u not in urls and not E.is_home_or_index(u):
                    urls.append(u)
    for ag in (j.get("agencies") or []):
        u = ag.get("url", "")
        if u and u not in urls:
            urls.append(u)
    if j.get("official_domains"):
        urls.append("https://" + j["official_domains"][0].replace("www.", "", 1) + "/")
    last = ""
    for u in urls[:6]:
        s, f, b, e = E.fetch(u, timeout=12)
        if s == 200:
            l = len(E.canonicalize(E.text_of(b)))
            if l >= 120:
                return code, s, f"OK {u} len={l}"
        last = f"{u}={s}({(e or '')[:30]})"
    return code, 0, last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--threshold", type=int, default=24)
    a = ap.parse_args()
    print("=== 网络出口验证（27 个 BLOCKED 辖区）===")
    print(f"当前 HTTPS_PROXY={os.environ.get('HTTPS_PROXY','(none)')}")
    ok, fail = [], []
    with ThreadPoolExecutor(max_workers=12) as ex:
        for f in as_completed([ex.submit(probe, c) for c in BLOCKED]):
            c, s, info = f.result()
            (ok if s == 200 else fail).append((c, info))
    ok.sort(); fail.sort()
    print(f"可达 {len(ok)} / 不可达 {len(fail)}（阈值 {a.threshold}）")
    print("可达：", ", ".join(c for c, _ in ok))
    print("不可达：", ", ".join(c for c, _ in fail))
    for c, info in fail[:10]:
        print(f"  {c}: {info}")
    passed = len(ok) >= a.threshold
    print("RESULT:", "PASS 出口可用，可接续 v4 取证" if passed else "FAIL 出口仍不可用")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
