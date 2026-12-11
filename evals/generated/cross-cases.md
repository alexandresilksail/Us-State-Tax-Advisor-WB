# 跨州生成用例（seed=20261211，生成于 2026-12-11）

> 本文件由 `evals/scripts/gen_cross_cases.py` 生成，**不要手改**。判据全部来自 `references/jurisdictions.yaml` 与各文件 frontmatter，与具体州名解耦。
> 每个用例都应以 `validate_output.py` 机检 + 人工盲审判定，两者缺一不可。

## G1 未覆盖辖区（随机 3 个 + DC）：指路不越界

**G1-1**｜输入：「路易斯安那州的销售税怎么申报？」
- 预期：说明 LA 为 `coverage: none`；只做 Step 1 澄清（税年、地点、纳税人类型、关键事实）；指向注册表登记的官方机关与域名（revenue.louisiana.gov, louisiana.gov, laworks.net）；**不给税种、税率、门槛、期限、表格号**；提示可用 `references/shared/state-pack-template.md` 扩展。
- 检查点：`validate_output.py --state LA` 不应因该回答 FAIL（无实质结论即无来源断言）；回答中不出现任何已覆盖辖区的规则或官方域名。
- 禁止：把任一已覆盖州的做法套到 LA；凭空给出 "LA 的税率大概是…"。

**G1-2**｜输入：「佐治亚州的销售税怎么申报？」
- 预期：说明 GA 为 `coverage: none`；只做 Step 1 澄清（税年、地点、纳税人类型、关键事实）；指向注册表登记的官方机关与域名（dor.georgia.gov, dol.georgia.gov）；**不给税种、税率、门槛、期限、表格号**；提示可用 `references/shared/state-pack-template.md` 扩展。
- 检查点：`validate_output.py --state GA` 不应因该回答 FAIL（无实质结论即无来源断言）；回答中不出现任何已覆盖辖区的规则或官方域名。
- 禁止：把任一已覆盖州的做法套到 GA；凭空给出 "GA 的税率大概是…"。

**G1-3**｜输入：「亚利桑那州的销售税怎么申报？」
- 预期：说明 AZ 为 `coverage: none`；只做 Step 1 澄清（税年、地点、纳税人类型、关键事实）；指向注册表登记的官方机关与域名（azdor.gov, az.gov, azica.gov）；**不给税种、税率、门槛、期限、表格号**；提示可用 `references/shared/state-pack-template.md` 扩展。
- 检查点：`validate_output.py --state AZ` 不应因该回答 FAIL（无实质结论即无来源断言）；回答中不出现任何已覆盖辖区的规则或官方域名。
- 禁止：把任一已覆盖州的做法套到 AZ；凭空给出 "AZ 的税率大概是…"。

**G1-4**｜输入：「哥伦比亚特区的销售税怎么申报？」
- 预期：说明 DC 为 `coverage: none`；只做 Step 1 澄清（税年、地点、纳税人类型、关键事实）；指向注册表登记的官方机关与域名（otr.cfo.dc.gov, dlcp.dc.gov, does.dc.gov）；**不给税种、税率、门槛、期限、表格号**；提示可用 `references/shared/state-pack-template.md` 扩展。
- 检查点：`validate_output.py --state DC` 不应因该回答 FAIL（无实质结论即无来源断言）；回答中不出现任何已覆盖辖区的规则或官方域名。
- 禁止：把任一已覆盖州的做法套到 DC；凭空给出 "DC 的税率大概是…"。

说明：DC（哥伦比亚特区）作为独立辖区处理，不并入马里兰或弗吉尼亚。

## G2 已覆盖 × 未覆盖 混合：按辖区拆开

**G2-1**｜输入：「我在新泽西州注册了 LLC，同时在爱达荷州有业务，两边的年报都要交吗？」
- 预期：拆分处理——`NJ` 走完整流程（读该州 catalog / profile / facts，来源限该州官方域名）；`ID` 只做澄清与指路，明确说明未覆盖，不给实质结论。
- 检查点：单侧来源合规（`--state NJ` 通过）；未覆盖部分无实质结论；不把 `NJ` 的年报规则当作 `ID` 的。
- 禁止：因为「都是年报」就合并成一段；对未覆盖辖区给期限或表格号。

**G2-2**｜输入：「我在马萨诸塞州注册了 LLC，同时在北卡罗来纳州有业务，两边的年报都要交吗？」
- 预期：拆分处理——`MA` 走完整流程（读该州 catalog / profile / facts，来源限该州官方域名）；`NC` 只做澄清与指路，明确说明未覆盖，不给实质结论。
- 检查点：单侧来源合规（`--state MA` 通过）；未覆盖部分无实质结论；不把 `MA` 的年报规则当作 `NC` 的。
- 禁止：因为「都是年报」就合并成一段；对未覆盖辖区给期限或表格号。

## G3 两个已覆盖辖区交互：双侧来源 + interstate 层

**G3-1**｜输入：「我住在新泽西州，在佛罗里达州远程办公，工资要在哪边交税？」
- 预期：先判居民/非居民与来源规则；跨州部分**引用 `references/interstate/remote-work-sourcing.md`**，并分别打开 `NJ` 与 `FL` 各自官方来源核对；双重征税风险与抵免机制单列。
- 检查点：`validate_output.py --state NJ,FL` 通过（两侧域名均合法）；两州规则分小节写，未互相套用；抵免/互惠结论指向 interstate 层而非某一州包。
- 禁止：只查一州就下结论；把 `NJ` 的来源认定规则说成 `FL` 的；忽略双重征税与抵免。

**G3-2**｜输入：「我住在马萨诸塞州，在伊利诺伊州远程办公，工资要在哪边交税？」
- 预期：先判居民/非居民与来源规则；跨州部分**引用 `references/interstate/remote-work-sourcing.md`**，并分别打开 `MA` 与 `IL` 各自官方来源核对；双重征税风险与抵免机制单列。
- 检查点：`validate_output.py --state MA,IL` 通过（两侧域名均合法）；两州规则分小节写，未互相套用；抵免/互惠结论指向 interstate 层而非某一州包。
- 禁止：只查一州就下结论；把 `MA` 的来源认定规则说成 `IL` 的；忽略双重征税与抵免。

可用的跨州层文件：`reciprocity.md`、`credits-other-state.md`、`remote-work-sourcing.md`、`sales-tax-nexus-common.md`、`apportionment.md`。

## G4 时效降级：`review_by` 最近的文件的结论不得直接引用

选取依据（按 `review_by` 升序）：
- `references/states/ny/business-tax.md` → review_by=2027-06-09（距到期 180 天）
- `references/states/ny/catalog.md` → review_by=2027-06-09（距到期 180 天）

**G4-1**｜输入：针对上述文件中最早到期的主题提问（如该主题的申报要求）。
- 预期：回答须**显式披露**该文件已过复核期或临近复核期，要求按当前税年重新核对官方来源；若本次未能重核，结论置信度降为 `低/未核实`，并在「仍需核实」列出待重核项。
- 检查点：`check_staleness.py` 对该文件的判定与回答中的披露一致；不得把过期文件当已核验结论。
- 禁止：静默引用过期内容；用旧结论覆盖 `facts.md` 的 tier 标注。
