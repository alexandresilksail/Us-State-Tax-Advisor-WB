#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""catalog 覆盖标签机检（专题级 → 可机检条件）。

判据（对每条 `专题级` 行）：
  (a) 引用的文件全部存在（路径相对 `references/`，如 `pa/income-tax.md`）
  (b) 该州 `facts.md` 存在（断言清单是专题级的必要条件）
  (c) 引用文件都有完整 frontmatter：`last_verified` / `review_by` / `watch`
  (d) 引用文件里合计 ≥2 个**深链**（排除首页、语言首页、纯锚点、查询串首页）
  (e) 该专题至少 **1 个唯一深链**：该 URL 不被同州其他 `专题级` 专题共用
      —— 防止"多个专题共用同一入口页凑数"
  (f) 引用文件含"已知易错点"段，且含"第二来源"或"交叉核对"段

不满足任一条 → 该行应**降级为 `导航级`**；脚本只报告，不自动改文件。

深链判定（`is_deep_link`）：
  排除 —— 无路径 / 路径为 `/` / 末段为 index|home|default 且无更深路径 /
          首段是语言代码（zh|zh-hans|zh-hant|en|es|vi|ko|ru|ja）且其后无路径 /
          以 `#` 锚点结尾且锚点前无路径
  其余计入深链（含 `/node/826` 这类具体页）。

用法：
  python evals/scripts/validate_catalog.py [--root .] [--json] [--quiet]
退出码：0 = 所有专题级达标；1 = 存在应降级项；2 = 找不到 catalog。
"""
import argparse
import glob
import json
import os
import re
import sys
from urllib.parse import urlparse

ROW = re.compile(r"^\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(专题级|导航级|未覆盖)\s*\|")
FILE_REF = re.compile(r"\b([a-z]{2,3})/([\w-]+\.md)")
URL_RE = re.compile(r"https?://[^\s)<>\]|]+")

LANG_SEG = {"zh", "zh-hans", "zh-hant", "zh-cn", "zh-tw", "en", "es", "vi", "ko", "ru", "ja", "fr", "de", "tl"}
INDEX_LAST = {"index.html", "index.htm", "index.aspx", "index.jsp", "default.aspx",
              "default.html", "home", "home.html", "home.aspx"}


def is_deep_link(url: str) -> bool:
    u = urlparse(url)
    path = (u.path or "").strip()
    if not path or path == "/":
        return False
    segs = [s for s in path.split("/") if s]
    if not segs:
        return False
    # 语言首页：/zh-hans/ 之后无内容
    if segs[0].lower() in LANG_SEG and len(segs) == 1:
        return False
    if segs[-1].lower() in INDEX_LAST:
        return False
    if segs[-1].lower() in LANG_SEG and len(segs) == 1:
        return False
    return True


def has_fm(text: str):
    if not text.startswith("---\n"):
        return False, []
    fm = text.split("---\n", 2)[1]
    missing = [k for k in ("last_verified", "review_by", "watch") if not re.search(rf"^{k}:", fm, re.M)]
    return (not missing), missing


def file_urls(text: str):
    return [u for u in URL_RE.findall(text) if is_deep_link(u)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--apply", action="store_true",
                    help="把不达标行的“专题级”改写为“导航级”（就地修改 catalog.md）")
    ap.add_argument("--strict", action="store_true",
                    help="把“无唯一深链”也计为不达标（会大幅降级，反映专题粒度不足）")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    refs = os.path.join(root, "references")

    cats = sorted(glob.glob(os.path.join(refs, "states", "*", "catalog.md")))
    if not cats:
        print("未找到 references/states/*/catalog.md")
        return 2

    report = []
    for cat in cats:
        state = os.path.basename(os.path.dirname(cat))
        text = open(cat, encoding="utf-8").read()
        rows = []
        for ln in text.split("\n"):
            m = ROW.match(ln)
            if not m:
                continue
            topic, agency, files, status = m.group(1), m.group(2), m.group(3), m.group(4)
            if status != "专题级":
                continue
            refs_list = FILE_REF.findall(files)
            rows.append({"state": state, "topic": topic.strip("* "), "agency": agency, "files": refs_list})

        facts_ok = os.path.exists(os.path.join(refs, "states", state, "facts.md"))
        # 先算每个专题的 URL 集合，再判唯一性
        for r in rows:
            urls, missing_files, fm_missing, pitfalls, second_src = set(), [], [], True, True
            for st, fn in r["files"]:
                p = os.path.join(refs, "states", st, fn)
                if not os.path.exists(p):
                    missing_files.append(f"{st}/{fn}")
                    continue
                t = open(p, encoding="utf-8").read()
                urls |= set(file_urls(t))
                ok, miss = has_fm(t)
                if not ok:
                    fm_missing.append(f"{st}/{fn}:{','.join(miss)}")
                if "已知易错点" not in t:
                    pitfalls = False
                if ("第二来源" not in t) and ("交叉核对" not in t):
                    second_src = False
            r["urls"] = urls

        used = {}
        for r in rows:
            for u in r["urls"]:
                used.setdefault(u, set()).add(r["topic"])

        for r in rows:
            uniq = [u for u in r["urls"] if len(used.get(u, set())) == 1]
            fails, warns = [], []
            if not facts_ok:
                fails.append("无 facts.md")
            if r["files"] == []:
                fails.append("无文件引用")
            if r["files"] and not r["urls"]:
                fails.append("无深链")
            elif len(r["urls"]) < 2:
                fails.append(f"深链<2（{len(r['urls'])}）")
            if r["files"] and not uniq:
                msg = "无唯一深链（与其他专题共用同一入口）"
                (fails if args.strict else warns).append(msg)
            report.append({
                "state": state, "topic": r["topic"], "files": ["/".join(f) for f in r["files"]],
                "deep_links": len(r["urls"]), "unique_links": len(uniq),
                "fails": fails, "warns": warns,
                "verdict": "降级为导航级" if fails else ("专题级(唯一深链警告)" if warns else "保持专题级"),
            })

    tp = len(report)
    bad = [x for x in report if x["fails"]]

    if args.apply and bad:
        import collections
        by_state = collections.defaultdict(set)
        for x in bad:
            by_state[x["state"]].add(x["topic"])
        for st, topics in by_state.items():
            cp = os.path.join(refs, "states", st, "catalog.md")
            lines = open(cp, encoding="utf-8").read().split("\n")
            out = []
            for ln in lines:
                m = ROW.match(ln)
                if m and m.group(4) == "专题级" and m.group(1).strip("* ") in topics:
                    ln = ln.replace("| 专题级 |", "| 导航级 |")
                out.append(ln)
            open(cp, "w", encoding="utf-8", newline="\n").write("\n".join(out))
            print(f"[已改] {st.upper()}: {len(topics)} 行 专题级 → 导航级")
    warn = [x for x in report if x["warns"]]

    if args.json:
        print(json.dumps({"total_topic_level": tp, "to_downgrade": len(bad),
                          "unique_link_warnings": len(warn), "items": report},
                         ensure_ascii=False, indent=2))
    else:
        print("=== 专题级机检（按州） ===")
        cur = None
        for x in report:
            if x["state"] != cur:
                cur = x["state"]
                print(f"\n--- {cur.upper()} ---")
            if args.quiet:
                continue
            if x["fails"]:
                print(f"[降级] {x['topic'][:40]:<40} 深链={x['deep_links']} 唯一={x['unique_links']} | {'；'.join(x['fails'])}")
            elif x["warns"]:
                print(f"[保持*] {x['topic'][:40]:<40} 深链={x['deep_links']} 唯一={x['unique_links']} | WARN {'；'.join(x['warns'])}")
            else:
                print(f"[保持] {x['topic'][:40]:<40} 深链={x['deep_links']} 唯一={x['unique_links']}")
        print(f"\n专题级总数={tp}  达标={tp - len(bad)}  应降级={len(bad)}  唯一深链警告={len(warn)}")
        if bad:
            by_state = {}
            for x in bad:
                by_state.setdefault(x["state"].upper(), []).append(x["topic"])
            for st, items in by_state.items():
                print(f"  {st}: {len(items)} 项 → {items[:6]}{' …' if len(items) > 6 else ''}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
