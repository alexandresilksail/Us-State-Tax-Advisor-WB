#!/usr/bin/env python3
"""validate_interstate.py [--quiet]

跨州数据完整性：
  1. 对任一覆盖州，其互惠伙伴若为覆盖州，reciprocity.yaml 必须有对应条目
  2. 互惠对两端各有 >=1 条官方证据（manifest 中 claim 归属该州）
  3. 覆盖州的 reciprocity 字段不得指向不存在的州对且不得为 unknown
  4. SST/便利规则/地方层五字段完整性由 derive_coverage 的门槛7负责，这里只看互惠
"""
import os
import sys
import io
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _evcommon as E


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    import yaml
    reg = E.load_registry()
    covered = {j["code"] for j in reg["jurisdictions"] if j.get("coverage") in ("full", "basic")}
    rx = yaml.safe_load(io.open(os.path.join(E.BASE, "references", "interstate", "data", "reciprocity.yaml"),
                                encoding="utf-8"))
    pairs = {frozenset(p["states"]): p for p in (rx.get("pairs") or [])}
    m = E.load_manifest()
    ev_states = {}
    for r in m.get("records", {}).values():
        ev_states.setdefault(r.get("state"), []).append(r)

    fails = []
    # 覆盖州 reciprocity 字段声明的州对
    for j in reg["jurisdictions"]:
        st = j["code"]
        if j.get("coverage") not in ("full", "basic"):
            continue
        rp = j.get("reciprocity") or {}
        declared = rp.get("pairs") or []
        if rp.get("status") == "unknown":
            fails.append(f"{st}: reciprocity status=unknown 未核验")
        for pid in declared:
            parts = [x.strip() for x in pid.split("-")]
            if len(parts) < 2:
                continue
            other = parts[1] if parts[0] == st else parts[0]
            key = frozenset([st, other])
            if key not in pairs:
                fails.append(f"{st}: 声明州对 {pid} 在 reciprocity.yaml 中缺失")
                continue
            if other in covered:
                # 两端证据：其中一端 claim 属于该州即可（证据按州归属）
                if not ev_states.get(st):
                    fails.append(f"{st}: 州对 {pid} 缺本端官方证据")
                if not ev_states.get(other):
                    fails.append(f"{st}: 州对 {pid} 缺 {other} 端官方证据")

    if a.json:
        import json as J
        print(J.dumps({"ok": not fails, "fails": fails, "covered": len(covered),
                       "pairs": len(pairs)}, ensure_ascii=False))
    else:
        print("=== 跨州互惠完整性（validate_interstate）===")
        print(f"覆盖州 {len(covered)} 个；互惠对 {len(pairs)} 对")
        if fails:
            print(f"FAIL {len(fails)} 项：")
            for x in fails[:60]:
                print("  -", x)
        else:
            print("PASS 覆盖州声明的互惠州对均有条目与两端证据")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
