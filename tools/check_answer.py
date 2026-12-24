# -*- coding: utf-8 -*-
"""检查回答静态硬约束：七段结构、来源域名、数字来源标记、风险声明、严肃场景零笑点。

用法：python tools/check_answer.py <answer.md> --state NY[,CA] [--serious] [--no-humor]
"""
import argparse
import os
import re
import sys

import yaml

SECTIONS = ["结论摘要", "适用前提", "分析", "下一步行动", "来源", "核验记录", "仍需核实"]
RISK = ("不构成法律或税务意见", "不构成法律", "不構成法律", "non-legal", "not legal advice")
SERIOUS = ("审计", "罚款", "刑事", "稽查", "遗产", "诉讼", "处罚", "audit", "penalty",
           "criminal", "litigation", "estate tax", "audited")
HUMOR = ("😄", "😅", "😂", "🤣", "开个玩笑", "幽默", "段子", "笑话", "调侃")
FEDERAL = {"irs.gov", "fincen.gov", "ssa.gov", "dol.gov", "treasury.gov", "cms.gov",
           "commerce.gov", "sba.gov", "uspto.gov", "eeoc.gov", "ftc.gov", "usps.gov",
           "congress.gov", "govinfo.gov", "ecfr.gov", "federalregister.gov"}
# 不得把名片当结论依据
CARD_AS_BASIS = ("据名片", "根据名片", "名片显示", "名片记载", "名片里写",
                 "as per the card", "according to the card", "the card states")
def host_of(url):
    from urllib.parse import urlparse
    h = urlparse(url).netloc.lower().split(":")[0]
    return h[4:] if h.startswith("www.") else h
def domain_ok(host, domains):
    return any(host == d or host.endswith("." + d) for d in domains)
def load_card(path):
    try:
        data = yaml.safe_load(open(path, encoding="utf-8"))
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--state", default="")
    ap.add_argument("--serious", action="store_true")
    ap.add_argument("--no-humor", action="store_true")
    ap.add_argument("--cards", default="us-state-tax-advisor/references/states")
    a = ap.parse_args()
    text = open(a.file, encoding="utf-8").read()
    errs = []
    heads = re.findall(r"^#{1,3}\s+(.+)$", text, re.M)
    for s in SECTIONS:
        if not any(s in h for h in heads):
            errs.append(f"缺段落：{s}")
    if not any(any(r.lower() in line.lower() for r in RISK) for line in text.splitlines()):
        errs.append("缺风险与边界声明")
    allowed = set(FEDERAL)
    for st in a.state.split(","):
        p = os.path.join(a.cards, st.strip().upper() + ".yaml")
        if os.path.exists(p):
            allowed |= {str(x).lower() for x in
                        (load_card(p).get("official_domains") or [])}
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        for u in re.findall(r"https?://[^\s|)>]+", line):
            host = host_of(u)
            if not domain_ok(host, allowed):
                errs.append(f"来源域名不在目标州官方域名或联邦白名单：{host}")
    for ln, line in enumerate(text.splitlines(), 1):
        if re.search(r"\d", line) and not re.search(r"\[S\d+\]|\[来源\d+\]|来源[:：]|^\||^#{1,3} ", line):
            if re.search(r"\d+(?:\.\d+)?\s*%|\$\s?\d+", line):
                errs.append(f"第 {ln} 行数值缺来源标记：{line.strip()[:80]}")
    for phrase in CARD_AS_BASIS:
        if phrase in text:
            errs.append(f"把名片当结论依据：{phrase}")
    serious = a.serious or any(k in text for k in SERIOUS)
    if (serious or a.no_humor) and any(k in text for k in HUMOR):
        errs.append("严肃场景或用户要求关闭幽默，但检测到笑点")
    if not (serious or a.no_humor):
        hits = sum(text.count(k) for k in HUMOR)
        if hits > 2:
            errs.append(f"幽默超过 2 处：{hits}")
    for e in errs:
        print("FAIL", e)
    print(f"CHECK={'PASS' if not errs else 'FAIL'} ERRORS={len(errs)} SERIOUS={serious}")
    sys.exit(1 if errs else 0)
if __name__ == "__main__":
    main()
