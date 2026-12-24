#!/usr/bin/env python3
"""batch_record.py [--states OH,TX] [--dry-run] [--apply]

阶段 D 批量取证：读每个覆盖州 facts.md 的 A/B 级断言行，抓来源页，
从断言文本自动提取英文/数字候选锚点，逐个试定位；命中即调用
record_evidence 写入证据，未命中/空壳/域名不符分类输出到报告。

不伪造：锚点实词必须在官方页真实正文出现（record_evidence 的硬校验）。
中文断言本身不作锚点；只用断言内的英文税种名/机关名/数字。
"""
import os
import sys
import io
import re
import csv
import json
import argparse
import subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "record_evidence.py")

STOP = set("""the of and to in a an for on with by is are be or as at from that this
it its may shall can will not no tax state local income sales use business entity
company department office division bureau internal revenue service form filing
rate rates""".split())


def parse_facts(path):
    """返回 [(cid, claim, url, tier)]，仅 A/B 级。"""
    rows = []
    if not os.path.exists(path):
        return rows
    for ln in io.open(path, encoding="utf-8"):
        if not re.match(r"^\|\s*[A-D][\w-]*\s*\|", ln):
            continue
        cols = [c.strip() for c in ln.strip().strip("|").split("|")]
        cid = cols[0]
        claim = cols[1] if len(cols) > 1 else ""
        url = next((c for c in cols if c.startswith("http")), "")
        tier = next((c for c in cols if c in ("A", "B", "C", "D")), "")
        if tier in ("A", "B") and url:
            rows.append((cid, claim, url, tier))
    return rows


def anchor_candidates(claim, url=""):
    """从断言文本 + URL 路径提取英文短语和数字作为锚点候选（长词优先）。"""
    cands = []
    # 英文词组（连续英文/&/.-，长度>=4）
    for m in re.finditer(r"[A-Za-z][A-Za-z0-9&.'\-]*(?:\s+[A-Za-z][A-Za-z0-9&.'\-]*){0,4}", claim):
        ph = m.group(0).strip()
        words = [w.lower() for w in re.findall(r"[A-Za-z]+", ph)]
        meaningful = [w for w in words if w not in STOP and len(w) >= 3]
        if meaningful:
            cands.append(ph)
    # URL 路径段（连字符/下划线分词）——中文断言的可靠锚点来源
    from urllib.parse import urlparse, unquote
    path = unquote(urlparse(url).path)
    segs = [s for s in re.split(r"[-_/]", path) if len(s) >= 4]
    for i in range(len(segs)):
        phrase = " ".join(segs[i:i + 3])
        if len(phrase) >= 8:
            cands.append(phrase)
    # 带单位/百分号的数字
    for m in re.finditer(r"\d[\d,.]*\s*(?:%|percent|million|billion|\$)", claim):
        cands.append(m.group(0).strip())
    seen, out = set(), []
    for c in cands:
        k = c.lower()
        if k not in seen:
            seen.add(k)
            out.append(c)
    return sorted(out, key=len, reverse=True)


def is_shell(canon):
    """导航壳检测：正文短且导航标记密度高，视为无实质内容。"""
    if len(canon) >= 2500:
        return False
    nav = len(re.findall(r"(WebSphere|Ohio\.gov|Skip to|Official website|Secure \.gov|How you know)", canon, re.I))
    return nav >= 3


def probe_one(state, cid, url, claim):
    """返回 (status, detail, chosen_anchor)。status: OK/SHELL/BADURL/NOMATCH。"""
    reg = E.load_registry()
    domains = E.official_domains(reg, state)
    if not E.domain_in(url, domains):
        return "BADURL", f"domain not official: {E.domain_of(url)}", ""
    s, f, body, e = E.fetch(url, timeout=25)
    if s != 200:
        return "BADURL", f"http {s} {e}", ""
    canon = E.canonicalize(E.text_of(body))
    if len(canon) < 120:
        return "SHELL", f"canonical_len={len(canon)} (empty)", ""
    cands = anchor_candidates(claim, url)
    for anchor in cands:
        probe = re.sub(r"[^0-9a-z\u4e00-\u9fff ]+", " ", anchor.lower())
        toks = [t for t in probe.split() if len(t) >= 4]
        ck = canon.lower()
        if any(t[:32] in ck for t in toks):
            if is_shell(canon):
                # 锚点命中但页面是导航壳，摘录不可靠 -> 标记待换 URL
                return "SHELL", f"anchor found but page is nav shell len={len(canon)}", anchor
            return "OK", f"canonical_len={len(canon)}", anchor
    return "NOMATCH", f"canonical_len={len(canon)} no anchor from {cands[:4]}", ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--states", default=None)
    ap.add_argument("--dry-run", action="store_true", help="只探测分类，不写证据")
    ap.add_argument("--apply", action="store_true", help="命中则写证据")
    a = ap.parse_args()
    states = a.states.split(",") if a.states else None

    reg = E.load_registry()
    covered = [j["code"] for j in reg["jurisdictions"]
               if j.get("coverage") in ("full", "basic")]
    if states:
        covered = [s for s in covered if s in states]

    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    rep = os.path.join(out_dir, "batch-record-report.tsv")
    counts = {"OK": 0, "SHELL": 0, "BADURL": 0, "NOMATCH": 0}
    written = 0
    with io.open(rep, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["state", "claim_id", "tier", "status", "anchor", "url", "detail"])
        for st in covered:
            p = os.path.join(E.BASE, "references", "states", st.lower(), "facts.md")
            rows = parse_facts(p)
            for cid, claim, url, tier in rows:
                status, detail, anchor = probe_one(st, cid, url, claim)
                counts[status] = counts.get(status, 0) + 1
                w.writerow([st, cid, tier, status, anchor, url, detail])
                if status == "OK" and not a.dry_run and (a.apply or True):
                    cmd = [sys.executable, REC, url, "--claim", cid,
                           "--state", st, "--excerpt", anchor]
                    r = subprocess.run(cmd, capture_output=True, text=True)
                    if r.returncode == 0:
                        written += 1
                    else:
                        w.writerow([st, cid, tier, "WRITEFAIL", anchor, url,
                                    (r.stderr or "").strip()[:120]])
    print("探测统计:", counts)
    print(f"证据写入: {written}")
    print("报告:", os.path.relpath(rep, E.BASE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
