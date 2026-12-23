#!/usr/bin/env python3
"""probe_officials.py [--timeout 12] [--workers 12]

预检可复现工具：对注册表 51 辖区的官方税务/州务卿域名做程序化 HTTP 探测，
统计能拿到 HTTP 200 正文的辖区比例。写入 evals/generated/probe-officials.tsv。
这是 v4 预检的硬数据：若大量辖区不可达，全量取证必然产生 BLOCKED。
"""
import os
import sys
import io
import csv
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E


def probe(job):
    code, domain = job
    url = "https://" + domain.replace("www.", "", 1) + "/"
    status, final, body, err = E.fetch(url, timeout=12)
    canon_len = len(E.canonicalize(E.text_of(body))) if status == 200 else 0
    return code, domain, status, canon_len, (err or "")[:60]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeout", type=int, default=12)
    ap.add_argument("--workers", type=int, default=12)
    a = ap.parse_args()

    reg = E.load_registry()
    jobs = []
    for j in reg["jurisdictions"]:
        doms = j.get("official_domains") or []
        if doms:
            jobs.append((j["code"], doms[0]))
    with ThreadPoolExecutor(max_workers=a.workers) as ex:
        futs = {ex.submit(probe, j): j for j in jobs}
        results = []
        for f in as_completed(futs):
            try:
                results.append(f.result())
            except Exception as e:
                c, d = futs[f]
                results.append((c, d, 0, 0, str(e)[:60]))

    results.sort()
    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "probe-officials.tsv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["state", "domain", "http_status", "canonical_len", "error"])
        w.writerows(results)

    ok_states = sorted({c for c, d, s, l, e in results if s == 200 and l >= 120})
    fail_states = sorted({c for c, d, s, l, e in results if not (s == 200 and l >= 120)})
    print("=== 官方站点程序化可达性探测（probe_officials）===")
    print(f"探测 {len(results)} 个辖区主域名；HTTP200+正文>=120字：{len(ok_states)} 个")
    print(f"可达：{', '.join(ok_states)}")
    print(f"不可达/需替代途径（{len(fail_states)}）：{', '.join(fail_states)}")
    print(f"明细：{os.path.relpath(out, E.BASE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
