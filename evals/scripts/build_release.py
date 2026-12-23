#!/usr/bin/env python3
"""build_release.py [--out DIR]

发布门禁：运行全部校验，全部退出码 0 且无 BLOCKED 才生成发布包。
任一辖区未通过 -> 拒绝生成，退出码 1，打印失败项。
发布包只含运行时文件（references/ + SKILL.md + README），不含 evals 内部账本。
开发期注册表可含 pending，但发布包产出前 derive_coverage 必须已把其挡下。
"""
import os
import sys
import io
import csv
import shutil
import argparse
import subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

CHECKS = [
    ("validate_claims", ["validate_claims.py", "--quiet"]),
    ("verify_evidence", ["verify_evidence.py", "--quiet"]),
    ("validate_traceability", ["validate_traceability.py", "--quiet"]),
    ("validate_interstate", ["validate_interstate.py", "--quiet"]),
    ("derive_coverage", ["derive_coverage.py", "--quiet"]),
    ("validate_catalog", ["validate_catalog.py", "--quiet"]),
    ("check_staleness", ["check_staleness.py", "--quiet"]),
    ("scan_hardcoded", ["scan_hardcoded.py"]),
    ("validate_output_selftest", ["validate_output.py", "--self-test"]),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(E.BASE, "dist", "release"))
    ap.add_argument("--skip-audit", action="store_true", help="跳过联网抽样（CI 可用）")
    a = ap.parse_args()

    sdir = os.path.dirname(os.path.abspath(__file__))
    results = []
    for name, argv in CHECKS:
        p = subprocess.run([sys.executable, os.path.join(sdir, argv[0])] + argv[1:],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        tail = " | ".join(p.stdout.strip().splitlines()[-2:])
        results.append((name, p.returncode, tail))
        print(f"[{'PASS' if p.returncode == 0 else 'FAIL'}] {name}: {tail}")

    if not a.skip_audit:
        p = subprocess.run([sys.executable, os.path.join(sdir, "audit_evidence.py"), "--sample", "0.2"],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        tail = " | ".join(p.stdout.strip().splitlines()[-2:])
        results.append(("audit_evidence", p.returncode, tail))
        print(f"[{'PASS' if p.returncode == 0 else 'FAIL'}] audit_evidence: {tail}")

    # BLOCKED 检查
    bp = os.path.join(E.BASE, "evals", "generated", "blocked.tsv")
    blocked = []
    if os.path.exists(bp):
        blocked = list(csv.DictReader(io.open(bp, encoding="utf-8"), delimiter="\t"))
    if blocked:
        states = sorted({r.get("state", "") for r in blocked})
        results.append(("blocked.tsv", 1, f"{len(blocked)} 条 BLOCKED: {', '.join(states)}"))
        print(f"[FAIL] blocked.tsv: {len(blocked)} 条，涉及 {', '.join(states)}")

    # coverage 合法性
    reg = E.load_registry()
    bad = [j["code"] for j in reg["jurisdictions"] if j.get("coverage") not in ("full", "basic")]
    if bad:
        results.append(("coverage", 1, "非法档位: " + ", ".join(bad)))
        print("[FAIL] coverage: 非法档位 " + ", ".join(bad))

    failed = [r for r in results if r[1] != 0]
    if failed:
        print(f"\n拒绝生成发布包：{len(failed)} 项门禁未通过。")
        return 1

    out = os.path.abspath(a.out)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out, exist_ok=True)
    for item in ("SKILL.md", "README.md", "references"):
        src = os.path.join(E.BASE, item)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(out, item))
        elif os.path.exists(src):
            shutil.copy2(src, os.path.join(out, item))
    print(f"\n发布包已生成：{out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
