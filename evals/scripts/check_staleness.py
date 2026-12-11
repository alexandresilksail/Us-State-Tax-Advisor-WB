#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""时效性检查（staleness gate）。

做三件事：
  1. 遍历 `references/**/*.md`，读取 frontmatter 的 `last_verified` / `review_by` /
     `watch`；缺字段、日期不可解析、`review_by < 今天` 一律报出。
  2. **按州**比对：`references/jurisdictions.yaml` 里每个辖区的 `last_verified`
     与该州包内文件的**最新** `last_verified` 比对——
     注册表更新 → META-MISMATCH（抬高了核验日）；注册表更旧 → META-LAG（补记即可）。
     `meta.last_verified` 只作"注册表结构版本"，不参与内容比对。
  3. `--soon N`：把 `review_by` 落在未来 N 天内（默认 30）的文件列为"即将到期"。

分级：
  EXPIRED   已过 review_by —— 该文件结论不得直接引用，须重新核验
  DUE-SOON  临近 review_by
  NO-FM     缺 frontmatter 或缺字段
  STALE-FM  review_by 早于 last_verified（自相矛盾）
  META-MISMATCH  注册表声称的核验日比州包内最新文件更新（不实）
  META-LAG       注册表落后于州包内最新文件（记账滞后，不影响结论）

用法：
  python evals/scripts/check_staleness.py [--root .] [--soon 30] [--json] [--quiet]
退出码：0 = 无 EXPIRED / NO-FM / STALE-FM；1 = 存在上述硬问题（DUE-SOON 不影响退出码）
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

FM_KEY = re.compile(r"^(last_verified|review_by|watch)\s*:\s*(.*)$", re.M)


def parse_date(s):
    s = (s or "").strip().strip('"').strip("'")
    for fmt in ("%Y-%m-%d", "%Y/%m/%d"):
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def read_fm(path):
    try:
        t = open(path, encoding="utf-8").read()
    except Exception:
        return None, "unreadable"
    if not t.startswith("---\n"):
        return {}, "no frontmatter"
    fm = t.split("---\n", 2)[1]
    d = {}
    for k, v in FM_KEY.findall(fm):
        d[k] = v.strip()
    return d, ""


def load_meta(path):
    try:
        import yaml
        with open(path, encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return (data or {}).get("meta") or {}, (data or {}).get("jurisdictions") or []
    except Exception:
        return {}, []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
    ap.add_argument("--soon", type=int, default=30)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    refs = os.path.join(root, "references")
    today = dt.date.today()
    soon = today + dt.timedelta(days=args.soon)

    items, problems = [], []
    for dp, dn, fs in os.walk(refs):
        dn[:] = [d for d in dn if d not in {".git", "__pycache__"}]
        for fn in sorted(fs):
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root).replace("\\", "/")
            fm, err = read_fm(p)
            if err:
                problems.append({"file": rel, "level": "NO-FM", "detail": err})
                items.append({"file": rel, "level": "NO-FM", "last_verified": None, "review_by": None})
                continue
            lv, rb = parse_date(fm.get("last_verified")), parse_date(fm.get("review_by"))
            missing = [k for k in ("last_verified", "review_by", "watch") if not fm.get(k)]
            if missing:
                problems.append({"file": rel, "level": "NO-FM", "detail": "缺字段 " + ",".join(missing)})
            if not lv or not rb:
                problems.append({"file": rel, "level": "NO-FM", "detail": "日期不可解析"})
                items.append({"file": rel, "level": "NO-FM", "last_verified": fm.get("last_verified"),
                              "review_by": fm.get("review_by")})
                continue
            if rb < lv:
                problems.append({"file": rel, "level": "STALE-FM",
                                 "detail": f"review_by({rb}) 早于 last_verified({lv})"})
            if rb < today:
                lvl = "EXPIRED"
                problems.append({"file": rel, "level": "EXPIRED", "detail": f"review_by={rb} 已过期 {(today - rb).days} 天"})
            elif rb <= soon:
                lvl = "DUE-SOON"
                problems.append({"file": rel, "level": "DUE-SOON", "detail": f"review_by={rb} 距到期 {(rb - today).days} 天"})
            else:
                lvl = "OK"
            items.append({"file": rel, "level": lvl, "last_verified": str(lv), "review_by": str(rb),
                          "watch": fm.get("watch", "")})

    # 注册表与州包日期错配：**按州比对**（每个辖区的 last_verified 与其州包内最新文件比）
    # meta.last_verified 只表示"注册表结构版本"，不参与内容比对。
    meta, juris = load_meta(os.path.join(refs, "jurisdictions.yaml"))
    meta_lv = parse_date(meta.get("last_verified"))
    mismatches = []
    for j in juris:
        if j.get("coverage") == "none":
            continue
        st = (j.get("pack_path") or "").split("/")[-1]
        if not st:
            continue
        reg_lv = parse_date(j.get("last_verified"))
        dates = []
        for it in items:
            if f"references/states/{st}/" in it["file"] and it["last_verified"]:
                d = parse_date(it["last_verified"])
                if d:
                    dates.append(d)
        if not reg_lv or not dates:
            continue
        pack_max = max(dates)
        if reg_lv > pack_max:
            mismatches.append({"state": j.get("code"), "kind": "claim_newer",
                               "registry": str(reg_lv), "newest_pack_file": str(pack_max)})
            problems.append({"file": f"references/states/{st}/", "level": "META-MISMATCH",
                             "detail": f"注册表称 {reg_lv} 已核验，但州包内最新文件只到 {pack_max}（抬高了核验日期）"})
        elif reg_lv < pack_max:
            problems.append({"file": f"references/states/{st}/", "level": "META-LAG",
                             "detail": f"注册表 {reg_lv} 落后于州包内最新文件 {pack_max}（补记即可）"})

    expired = [p for p in problems if p["level"] == "EXPIRED"]
    nofm = [p for p in problems if p["level"] == "NO-FM"]
    badfm = [p for p in problems if p["level"] == "STALE-FM"]
    due = [p for p in problems if p["level"] == "DUE-SOON"]

    if args.json:
        print(json.dumps({"today": str(today), "files": len(items), "problems": problems,
                          "meta_mismatch": mismatches}, ensure_ascii=False, indent=2))
    else:
        print(f"=== 时效检查（今天 {today}；提醒窗口 {args.soon} 天）===")
        print(f"扫描文件 {len(items)} 个")
        for label, group in (("EXPIRED 已过期", expired), ("NO-FM 缺 frontmatter", nofm),
                             ("STALE-FM 日期自相矛盾", badfm), ("DUE-SOON 临近到期", due)):
            if not group:
                continue
            print(f"\n-- {label}: {len(group)}")
            for p in group[: (8 if args.quiet else 200)]:
                print(f"   {p['file']:<62} {p['detail']}")
        if mismatches:
            print(f"\n-- META-MISMATCH: {len(mismatches)}")
            for m in mismatches:
                print(f"   {m['state']}: meta={m['meta']} pack={m['newest_pack_file']}")
        print(f"\n汇总：EXPIRED={len(expired)} NO-FM={len(nofm)} STALE-FM={len(badfm)} "
              f"DUE-SOON={len(due)} META-MISMATCH={len(mismatches)}")
    return 1 if (expired or nofm or badfm) else 0


if __name__ == "__main__":
    sys.exit(main())
