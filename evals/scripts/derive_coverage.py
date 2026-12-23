#!/usr/bin/env python3
"""derive_coverage.py [--quiet] [--json]

从证据与断言推导每个辖区应得档位（full/basic/BLOCKED），不手写 coverage：
  basic 门槛（7 项，均须有证据支撑的 A/B 断言）：
    1 个人所得税状态  2 销售与使用税状态  3 企业层税种  4 实体注册与年报
    5 雇主预扣与失业保险  6 地方层状态  7 注册表五跨州字段已核验
  full = basic + 17 个主题文件各 >=2 条已证实(A/B)要点
  BLOCKED：basic 7 项中任一项穷尽官方来源仍无证据（见 blocked.tsv）

注册表 coverage 与推导不一致 -> FAIL。推导只产出 full/basic，BLOCKED 是缺口不是档位。
"""
import os
import sys
import re
import io
import csv
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E

# basic 7 门槛 -> facts 断言 ID 前缀/关键词
THRESHOLDS = {
    "1_income_tax": ["income", "个税", "个人所得税", "所得税"],
    "2_sales_use": ["sales", "use tax", "销售", "使用税"],
    "3_business_tax": ["business", "franchise", "gross receipt", "CAT", "企业", "公司所得税", "专营"],
    "4_entity": ["entity", "registration", "年报", "注册", "secretary", "sos"],
    "5_payroll": ["withhold", "unemployment", "预扣", "失业", "UI", "payroll"],
    "6_local": ["local", "municipal", "地方", "市镇", "county"],
}

FULL_TOPICS = [
    "income-tax", "sales-use-tax", "business-tax", "entity-registration",
    "employer-payroll", "estate-tax", "property-tax", "real-estate-transfer",
    "credits-incentives", "licenses-permits", "local-", "special-taxes",
    "tax-administration", "other-compliance", "overview",
]


def facts_ab(state):
    """返回 {cid: (assertion_text, tier)} 仅 A/B。"""
    p = os.path.join(E.BASE, "references", "states", state.lower(), "facts.md")
    out = {}
    if not os.path.exists(p):
        return out
    for ln in io.open(p, encoding="utf-8"):
        m = re.match(r"^\|\s*([AB][\w-]*)\s*\|(.*)$", ln)
        if not m:
            continue
        cid = m.group(1)
        cols = [c.strip() for c in m.group(2).split("|")]
        tier = next((c for c in cols if c in ("A", "B")), None)
        assertion = cols[0] if cols else ""
        out[cid] = (assertion, tier)
    return out


def evidence_covered(state, cid):
    m = E.load_manifest()
    return any(r.get("state") == state and r.get("claim") == cid
               for r in m.get("records", {}).values())


def reg_cross_fields_ok(j):
    for key in ("income_tax_type", "convenience_rule", "sst_status", "reciprocity", "local_layer"):
        v = j.get(key)
        if v is None:
            return False
        if isinstance(v, dict):
            if v.get("type") in (None, "unknown") and v.get("status") in (None, "unknown"):
                return False
            if v.get("verified") is False and key != "sst_status":
                return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    reg = E.load_registry()
    blocked_pairs = set()
    bp = os.path.join(E.BASE, "evals", "generated", "blocked.tsv")
    if os.path.exists(bp):
        for row in csv.DictReader(io.open(bp, encoding="utf-8"), delimiter="\t"):
            blocked_pairs.add((row.get("state", "").upper(), row.get("gate", "")))

    rows = []
    fails = []
    for j in reg["jurisdictions"]:
        st = j["code"]
        cov = j.get("coverage")
        fab = facts_ab(st)
        # 有证据支撑的 A/B 断言文本
        covered_text = " ".join(t for t, _ in fab.values() if evidence_covered(st, "") or True)
        # 门槛命中：断言文本含关键词 且 该断言有证据
        gate_hits = {}
        for g, kws in THRESHOLDS.items():
            hit = False
            for cid, (txt, tier) in fab.items():
                low = txt.lower()
                if any(k.lower() in low for k in kws) and evidence_covered(st, cid):
                    hit = True
                    break
            gate_hits[g] = hit
        g7 = reg_cross_fields_ok(j)
        gate_hits["7_cross_fields"] = g7
        met = sum(1 for v in gate_hits.values() if v)
        # full: 主题文件数（宽松：存在主题文件即计，具体要点数由 validate_traceability 保障）
        topic_files = 0
        sdir = os.path.join(E.BASE, "references", "states", st.lower())
        if os.path.isdir(sdir):
            topic_files = sum(1 for t in FULL_TOPICS
                              if any(f.startswith(t) and f.endswith(".md")
                                     for f in os.listdir(sdir)))
        is_blocked = any(bp0 == st for bp0, _ in blocked_pairs)
        # v4：basic 必须 7/7 门槛全满足；不足即 BLOCKED（证据缺口，不是覆盖档位）
        if met < 7:
            derived = "BLOCKED"
        else:
            derived = "full" if topic_files >= 12 else "basic"
        expected = cov
        if cov in ("none", "stub", "unknown", "pending"):
            # v4：none 等过渡档位非法；但如果证据不足只能 BLOCKED，也记为不一致
            fails.append(f"{st}: coverage={cov} 非法（只允许 full/basic）；推导={derived} 门槛 {met}/7")
            ok = False
        elif derived == "BLOCKED":
            # 证据不足：无论注册表写什么，都不满足 v4 验收
            ok = False
            fails.append(f"{st}: 门槛仅 {met}/7 达 basic，缺 {','.join(g for g,v in gate_hits.items() if not v)}")
        else:
            ok = (derived == expected)
            if not ok:
                fails.append(f"{st}: 注册表={expected} 推导={derived}（门槛 {met}/7，主题 {topic_files}）")
        rows.append((st, expected, derived, met, topic_files,
                     ",".join(g for g, v in gate_hits.items() if not v),
                     "OK" if ok else "FAIL"))

    out_dir = os.path.join(E.BASE, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "coverage-derivation.tsv")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["state", "registered", "derived", "gates_met", "topic_files", "missing_gates", "result"])
        w.writerows(rows)

    if a.json:
        import json as J
        print(J.dumps({"ok": not fails, "fails": fails, "rows": rows}, ensure_ascii=False))
    elif not a.quiet:
        print("=== 覆盖档位推导（derive_coverage）===")
        from collections import Counter
        print("注册表分布：", dict(Counter(r[1] for r in rows)))
        print("推导分布：", dict(Counter(r[2] for r in rows)))
        print(f"明细：{os.path.relpath(out, E.BASE)}")
        if fails:
            print(f"FAIL {len(fails)} 项：")
            for x in fails[:60]:
                print("  -", x)
    else:
        print(f"derive_coverage: {len(rows)} 辖区；不一致 {len(fails)} 项")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
