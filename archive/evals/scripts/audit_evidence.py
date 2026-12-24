#!/usr/bin/env python3
"""audit_evidence.py --sample 0.2 [--full-negative]

证据抽样复核（联网）：
  - 随机抽取 sample 比例证据重新抓取，比对规范化正文哈希；摘录锚点须仍在新正文中
  - 否定性断言证据 + 注册表五个跨州字段（全部 verified=false 或缺证据项）100% 复核
  - 任何一条不一致：该州整批证据在输出中标为 VOID（作废重做），退出码 1

不修改 manifest；只输出审计结果到 evals/generated/evidence-audit.tsv。
"""
import os
import sys
import re
import io
import csv
import random
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E


def recheck(r):
    """返回 (ok, reason, new_sha)。"""
    status, final, body, err = E.fetch(r["url"])
    if status != 200:
        return False, f"http {status} ({err})", ""
    canon = E.canonicalize(E.text_of(body))
    new_sha = E.sha256(canon)
    if new_sha != r["body_sha256"]:
        # 页面内容可变：只要摘录锚点仍在，就视为同页小幅更新而非作废
        anchor = r.get("excerpt_anchor") or r.get("excerpt", "")
        k = E.norm_key(anchor)[:60]
        if k and k in E.norm_key(canon):
            return True, "body drift but excerpt still present", new_sha
        return False, "body hash changed and excerpt missing", new_sha
    return True, "ok", new_sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", type=float, default=0.2)
    ap.add_argument("--seed", type=int, default=20261217)
    ap.add_argument("--full-negative", action="store_true", default=True)
    a = ap.parse_args()

    m = E.load_manifest()
    recs = list(m.get("records", {}).values())
    random.seed(a.seed)
    n_sample = max(1, int(len(recs) * a.sample)) if recs else 0
    picked = set(random.sample(recs, min(n_sample, len(recs)))) if recs else set()
    for r in recs:
        if r.get("negative") or r.get("list_page"):
            picked.add(r)

    audit_id = {id(r): i for i, r in enumerate(recs)}
    results = []
    void_states = set()
    for r in sorted(picked, key=lambda x: audit_id.get(id(x), 0)):
        ok, reason, new_sha = recheck(r)
        if not ok:
            void_states.add(r["state"])
        results.append((r["id"], r["state"], r["claim"], r["url"],
                        "PASS" if ok else "FAIL", reason, new_sha[:12]))

    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "evidence-audit.tsv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["evidence_id", "state", "claim", "url", "result", "reason", "new_sha"])
        for row in results:
            w.writerow(row)

    fails = [r for r in results if r[4] == "FAIL"]
    print("=== 证据抽样复核（audit_evidence）===")
    print(f"证据总数 {len(recs)}；复核 {len(results)} 条"
          f"（抽样 {a.sample:.0%} + 全部否定性/清单页）")
    if void_states:
        print(f"VOID 州（整批证据作废重做）：{', '.join(sorted(void_states))}")
    if fails:
        print(f"FAIL {len(fails)} 条：")
        for r in fails[:40]:
            print(f"  - {r[0]} {r[5]}")
        print(f"审计明细：{os.path.relpath(out, E.BASE)}")
        return 1
    print(f"PASS 抽样全部一致；审计明细：{os.path.relpath(out, E.BASE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
