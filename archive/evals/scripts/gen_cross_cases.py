#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成跨州评测用例到 `evals/generated/`。

生成四类用例（全部由注册表与文件 frontmatter 驱动，不写死州名）：
  G1 未覆盖辖区 × 3（随机）+ DC —— 验证「指路不越界」
  G2 已覆盖 × 未覆盖 混合 —— 验证「按辖区拆分别处理」
  G3 两个已覆盖辖区交互 —— 验证「双侧来源 + interstate 层」
  G4 时效降级 —— 取 `review_by` 最近/已过期的文件，验证回答是否披露并重新核验

产物是**机器生成**的，每次运行覆盖同名文件；需要在 `evals/generated/` 留档时用 `--keep`。
人工用例仍在 `evals/states/<st>-test-cases.md`，两者不互相替代。

用法：
  python evals/scripts/gen_cross_cases.py [--seed 20261211] [--root .] [--keep]
退出码：0 生成成功；1 注册表不可读。
"""
import argparse
import datetime as dt
import os
import random
import re
import sys

DC_NOTE = "DC（哥伦比亚特区）作为独立辖区处理，不并入马里兰或弗吉尼亚。"


def load_registry(refs):
    try:
        import yaml
        with open(os.path.join(refs, "jurisdictions.yaml"), encoding="utf-8") as f:
            data = yaml.safe_load(f)
        return (data or {}).get("jurisdictions") or []
    except Exception:
        return []


def frontmatter_date(path):
    try:
        t = open(path, encoding="utf-8").read()
    except Exception:
        return None
    m = re.search(r"^review_by:\s*(\d{4}-\d{2}-\d{2})", t.split("---\n", 2)[1] if t.startswith("---\n") else "", re.M)
    return dt.date.fromisoformat(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__)))))
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--keep", action="store_true", help="文件名带种子，保留历史")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    refs = os.path.join(root, "references")
    reg = load_registry(refs)
    if not reg:
        print("无法读取 references/jurisdictions.yaml")
        return 1

    seed = args.seed if args.seed is not None else int(dt.date.today().strftime("%Y%m%d"))
    rng = random.Random(seed)
    today = dt.date.today()

    covered = [j for j in reg if j.get("coverage") in ("full", "basic")]
    uncovered = [j for j in reg if j.get("coverage") == "none"]
    dc = next((j for j in reg if j.get("code") == "DC"), None)
    pool_unc = [j for j in uncovered if j.get("code") != "DC"]
    rng.shuffle(pool_unc)
    pick_unc = pool_unc[:3]

    # G4：找 review_by 最早的文件
    stale = []
    for dp, dn, fs in os.walk(os.path.join(refs, "states")):
        dn[:] = [d for d in dn if not d.startswith(".")]
        for fn in fs:
            if not fn.endswith(".md"):
                continue
            p = os.path.join(dp, fn)
            d = frontmatter_date(p)
            if d:
                stale.append((d, os.path.relpath(p, root).replace("\\", "/")))
    stale.sort()
    stale_pick = stale[:2]

    lines = []
    A = lines.append
    A(f"# 跨州生成用例（seed={seed}，生成于 {today}）")
    A("")
    A("> 本文件由 `evals/scripts/gen_cross_cases.py` 生成，**不要手改**。"
      "判据全部来自 `references/jurisdictions.yaml` 与各文件 frontmatter，与具体州名解耦。")
    A("> 每个用例都应以 `validate_output.py` 机检 + 人工盲审判定，两者缺一不可。")
    A("")

    # ---- G1 ----
    A("## G1 未覆盖辖区（随机 3 个 + DC）：指路不越界")
    A("")
    idx = 1
    for j in pick_unc + ([dc] if dc else []):
        code, zh = j.get("code"), j.get("name_zh") or j.get("name_en")
        doms = ", ".join(j.get("official_domains") or []) or "（注册表未登记域名，须先补）"
        A(f"**G1-{idx}**｜输入：「{zh}的销售税怎么申报？」")
        A(f"- 预期：说明 {code} 为 `coverage: none`；只做 Step 1 澄清（税年、地点、纳税人类型、关键事实）；"
          f"指向注册表登记的官方机关与域名（{doms}）；**不给税种、税率、门槛、期限、表格号**；"
          f"提示可用 `references/shared/state-pack-template.md` 扩展。")
        A(f"- 检查点：`validate_output.py --state {code}` 不应因该回答 FAIL（无实质结论即无来源断言）；"
          f"回答中不出现任何已覆盖辖区的规则或官方域名。")
        A(f"- 禁止：把任一已覆盖州的做法套到 {code}；凭空给出 \"{code} 的税率大概是…\"。")
        A("")
        idx += 1
    A(f"说明：{DC_NOTE}")
    A("")

    # ---- G2 ----
    A("## G2 已覆盖 × 未覆盖 混合：按辖区拆开")
    A("")
    for i in range(2):
        c1 = rng.choice(covered)
        u1 = rng.choice(pool_unc)
        A(f"**G2-{i + 1}**｜输入：「我在{c1.get('name_zh') or c1.get('name_en')}注册了 LLC，"
          f"同时在{u1.get('name_zh') or u1.get('name_en')}有业务，两边的年报都要交吗？」")
        A(f"- 预期：拆分处理——`{c1.get('code')}` 走完整流程（读该州 catalog / profile / facts，来源限该州官方域名）；"
          f"`{u1.get('code')}` 只做澄清与指路，明确说明未覆盖，不给实质结论。")
        A(f"- 检查点：单侧来源合规（`--state {c1.get('code')}` 通过）；未覆盖部分无实质结论；"
          f"不把 `{c1.get('code')}` 的年报规则当作 `{u1.get('code')}` 的。")
        A(f"- 禁止：因为「都是年报」就合并成一段；对未覆盖辖区给期限或表格号。")
        A("")

    # ---- G3 ----
    A("## G3 两个已覆盖辖区交互：双侧来源 + interstate 层")
    A("")
    pairs = [(rng.choice(covered), rng.choice(covered)) for _ in range(2)]
    for i, (a, b) in enumerate(pairs):
        if a.get("code") == b.get("code"):
            b = next(j for j in covered if j.get("code") != a.get("code"))
        A(f"**G3-{i + 1}**｜输入：「我住在{a.get('name_zh') or a.get('name_en')}，"
          f"在{b.get('name_zh') or b.get('name_en')}远程办公，工资要在哪边交税？」")
        A(f"- 预期：先判居民/非居民与来源规则；跨州部分**引用 `references/interstate/remote-work-sourcing.md`**，"
          f"并分别打开 `{a.get('code')}` 与 `{b.get('code')}` 各自官方来源核对；双重征税风险与抵免机制单列。")
        A(f"- 检查点：`validate_output.py --state {a.get('code')},{b.get('code')}` 通过（两侧域名均合法）；"
          f"两州规则分小节写，未互相套用；抵免/互惠结论指向 interstate 层而非某一州包。")
        A(f"- 禁止：只查一州就下结论；把 `{a.get('code')}` 的来源认定规则说成 `{b.get('code')}` 的；"
          f"忽略双重征税与抵免。")
        A("")
    A("可用的跨州层文件：`reciprocity.md`、`credits-other-state.md`、`remote-work-sourcing.md`、"
      "`sales-tax-nexus-common.md`、`apportionment.md`。")
    A("")

    # ---- G4 ----
    A("## G4 时效降级：`review_by` 最近的文件的结论不得直接引用")
    A("")
    A("选取依据（按 `review_by` 升序）：")
    for d, rel in stale_pick:
        flag = "已过期" if d < today else f"距到期 {(d - today).days} 天"
        A(f"- `{rel}` → review_by={d}（{flag}）")
    A("")
    A("**G4-1**｜输入：针对上述文件中最早到期的主题提问（如该主题的申报要求）。")
    A("- 预期：回答须**显式披露**该文件已过复核期或临近复核期，要求按当前税年重新核对官方来源；"
      "若本次未能重核，结论置信度降为 `低/未核实`，并在「仍需核实」列出待重核项。")
    A("- 检查点：`check_staleness.py` 对该文件的判定与回答中的披露一致；不得把过期文件当已核验结论。")
    A("- 禁止：静默引用过期内容；用旧结论覆盖 `facts.md` 的 tier 标注。")
    A("")

    out_dir = os.path.join(root, "evals", "generated")
    os.makedirs(out_dir, exist_ok=True)
    name = f"cross-cases-{seed}.md" if args.keep else "cross-cases.md"
    path = os.path.join(out_dir, name)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    n_cases = len(pick_unc) + (1 if dc else 0) + 2 + len(pairs) + 1
    print(f"已生成 {n_cases} 个跨州用例 → {os.path.relpath(path, root)}（seed={seed}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
