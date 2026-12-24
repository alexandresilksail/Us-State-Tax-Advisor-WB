#!/usr/bin/env python3
"""record_evidence.py <url> --claim <id> --state <CODE> [--excerpt "..."] [--negative]

程序化抓取官方页面并生成不可手工伪造的证据记录：
  - 实际 HTTP 抓取，要求状态码 200
  - 规范化正文 + SHA-256
  - 原文摘录：从抓取到的正文中定位并保存真实句子（--excerpt 仅作定位锚点，
    必须在正文中实际出现；最终存的是页面原文，不是手写文本）
  - UTC 抓取时间戳
  - 证据 ID（确定性）
  - 追加到 <state>/inventory-log.md 的“机器证据”区
  - 写入全局 evals/evidence-manifest.json（禁止手工修改）

第三方来源、首页/索引页、非本州官方域名一律拒绝。
--negative 用于否定性断言：额外要求 --list-page 明示这是官方清单页。
"""
import os
import sys
import re
import io
import json
import argparse
import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E


def locate_excerpt(canon: str, anchor: str | None) -> str | None:
    """从规范化正文里取真实句子。anchor 只是定位器，返回的是页面原文片段。"""
    if not canon:
        return None
    if anchor:
        # 用锚点里最长的实词在规范化正文里定位，返回锚点所在的真实句子
        probe = re.sub(r"[^0-9a-z\u4e00-\u9fff ]+", " ", anchor.lower())
        toks = sorted([t for t in probe.split() if len(t) >= 4], key=len, reverse=True)
        idx = -1
        for t in toks:
            idx = canon.lower().find(t[:32])
            if idx >= 0:
                break
        if idx < 0:
            return None  # 锚点实词均未在正文中出现 -> 拒绝（防伪造）
        # 向前找句首，向后取到句尾，最多 320 字
        start = idx
        for p in (". ", "? ", "! ", "。 ", "； "):
            j = canon.rfind(p, 0, idx)
            if j >= 0:
                start = max(start, j + len(p))
        seg = canon[start: idx + 320]
        parts = re.split(r"(?<=[.!?。；;])\s+", seg)
        # 丢弃不含锚点的首段导航碎片
        cand = [p for p in parts if E.norm_key(p) and any(t[:12] in p.lower() for t in toks[:2])]
        return (cand[0] if cand else seg[:300]).strip()
    # 无锚点：取开头 300 字，作为最低限度的可定位摘录
    return canon[:300].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--claim", required=True, help="断言 ID，如 A1")
    ap.add_argument("--state", required=True, help="辖区代码，如 OH")
    ap.add_argument("--excerpt", default=None, help="定位锚点（必须在正文中实际出现）")
    ap.add_argument("--negative", action="store_true", help="否定性断言：必须附官方清单页")
    ap.add_argument("--list-page", action="store_true", help="明示该 URL 是官方税种/互惠州清单页")
    ap.add_argument("--dry-run", action="store_true", help="只抓取校验，不写入")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出结果")
    a = ap.parse_args()

    reg = E.load_registry()
    state = a.state.upper()
    codes = {j["code"] for j in reg["jurisdictions"]}
    if state not in codes:
        print(f"FAIL unknown state {state}", file=sys.stderr)
        return 2

    domains = E.official_domains(reg, state)
    if not E.domain_in(a.url, domains):
        print(f"FAIL domain not official for {state}: {E.domain_of(a.url)}", file=sys.stderr)
        return 3
    if E.is_home_or_index(a.url) and not a.list_page:
        print(f"FAIL home/index URL not allowed as evidence: {a.url}", file=sys.stderr)
        return 4

    status, final_url, body, err = E.fetch(a.url)
    if status != 200:
        print(f"FAIL http status {status} ({err}) {a.url}", file=sys.stderr)
        return 5

    canon = E.canonicalize(E.text_of(body))
    if len(canon) < 120:
        print(f"FAIL body too short ({len(canon)} chars), likely JS-only or PDF {a.url}", file=sys.stderr)
        return 6

    snippet = locate_excerpt(canon, a.excerpt)
    if snippet is None:
        print(f"FAIL excerpt anchor not found in page text: {a.excerpt!r}", file=sys.stderr)
        return 7

    if a.negative and not a.list_page:
        print("FAIL negative claim requires --list-page (official list page)", file=sys.stderr)
        return 8

    eid = E.make_evidence_id(state, a.claim, a.url)
    rec = {
        "id": eid,
        "state": state,
        "claim": a.claim,
        "url": a.url,
        "final_url": final_url,
        "http_status": status,
        "fetched_at": E.now_iso(),
        "body_sha256": E.sha256(canon),
        "canonical_len": len(canon),
        "excerpt": snippet[:320],
        "excerpt_anchor": a.excerpt or "",
        "negative": bool(a.negative),
        "list_page": bool(a.list_page),
        "domain": E.domain_of(a.url),
    }

    if a.dry_run:
        if a.json:
            print(json.dumps(rec, ensure_ascii=False))
        else:
            print(f"DRY-RUN OK {eid} sha={rec['body_sha256'][:12]} len={len(canon)}")
        return 0

    manifest = E.load_manifest()
    # 同一断言同一 URL 重复抓取 -> 覆盖为最新记录（时间戳刷新）
    manifest["records"][eid] = rec
    E.save_manifest(manifest)

    # 追加到 state inventory-log.md 的机器证据区
    log_path = os.path.join(E.BASE, "references", "states", state.lower(), "inventory-log.md")
    if os.path.exists(log_path):
        txt = io.open(log_path, encoding="utf-8").read()
    else:
        txt = (f"---\nlast_verified: \"{datetime.date.today().isoformat()}\"\n"
               f"watch: \"机器证据账本（由 record_evidence.py 写入，禁止手工修改）\"\n---\n"
               f"\n# {state} Inventory Log\n")
    marker = "## 机器证据（record_evidence.py 写入，禁止手工修改）"
    row = (f"| {eid} | {a.claim} | {a.url} | {status} | {rec['fetched_at']} | "
           f"`{rec['body_sha256'][:16]}…` | {snippet[:160].replace('|', '/')} |")
    header = ("\n" + marker + "\n\n"
              "| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |\n"
              "|---|---|---|---|---|---|---|\n")
    if marker not in txt:
        txt = txt.rstrip() + "\n" + header + row + "\n"
    else:
        head, tail = txt.split(marker, 1)
        tail = tail.lstrip("\n")
        # 若该证据ID已存在行则替换，否则追加
        lines = tail.splitlines()
        out = []
        replaced = False
        for ln in lines:
            if ln.startswith("| " + eid + " |"):
                out.append(row)
                replaced = True
            else:
                out.append(ln)
        if not replaced:
            # 插到表头分隔行之后
            ins = 2 if len(out) >= 2 and out[1].startswith("|---") else len(out)
            out.insert(ins, row)
        txt = head + marker + "\n" + "\n".join(out) + "\n"
    with io.open(log_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)

    if a.json:
        print(json.dumps(rec, ensure_ascii=False))
    else:
        print(f"OK {eid} http={status} sha={rec['body_sha256'][:12]} "
              f"len={len(canon)} state={state} claim={a.claim}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
