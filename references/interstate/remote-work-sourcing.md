---
last_verified: 2026-12-11
review_by: 2027-12-11
watch: "跨州规则（互惠、抵免、来源认定、关联门槛、分摊）的上位法变动"
---

# Interstate — Remote-Work Sourcing（远程办公所得来源规则）

远程办公下，同一笔工资常被两州同时主张。核心变量是"**雇主便利规则（convenience of the employer rule）**"：若雇主所在州有该规则，非居民雇员在家远程工作、若系"为自身便利"而非"雇主必要"，该工资可被归属到雇主所在州。**各州规则不同，绝不能把一州规则当作另一州规则。**

## NY — New York convenience of the employer rule（纽约州有本州规则）

- NY 对**非居民**：若主要办公地在 NY，则在 **NY 以外远程工作的天数，通常仍视为在 NY 工作**，除非雇主在该远程地点建立了 **bona fide employer office**。因此非居民可能就远程办公工资缴 NY 税。
- 来源（官方）：
  - TSB-M-06(5)I — Application of the Convenience of the Employer Test to Telecommuters and Others: https://tax.ny.gov/pubs_and_bulls/memos/income_memos_2006.htm
  - Nonresident / telecommuting FAQ: https://tax.ny.gov/pit/file/nonresident-faqs.htm

## NJ — New Jersey 的**有条件性（对等性）便利规则**（P.L.2023, c.125）

- **NJ 不是"没有便利规则"，也不是"NY 式一律归属"**：NJ 实行**有条件性 / 对等性（conditional / reciprocal）**便利规则。自 2023-01-01 起，对为 **NJ 雇主**工作、且居住在**同样设有类似便利规则之州**的非居民，**沿用该非居民居民州的便利规则**判定 NJ 来源。
- 官方列举的触发州：Delaware、Nebraska、New York 等（清单以现行法案与 NJ 指引为准，见 `states/nj/facts.md` D1）。
- 例：纽约居民为 NJ 雇主远程工作 → 按 **NY 的**便利规则判定是否构成 NJ 来源所得。
- **不适用**：宾州居民（因 NJ–PA 互惠协定，见 `data/reciprocity.yaml` 的 PA-NJ 州对）；CT 居民（NJ 认为 CT 规则具对等性质，另见同文件）。
- 若该非居民**全年完全未在 NJ 实际提供服务**，一般因缺乏最低联系而不归属 NJ（须个案核对）。
- 表述要求：必须写"有条件性/对等性"并说明触发条件；只写"NJ 没有便利规则"或"NJ 属便利规则州"都不合格（回归见 `evals/regression-cases.md` R4）。
- 来源（官方，访问 2026-12-15）：
  - Convenience of the Employer Sourcing Rule: https://www.nj.gov/treasury/taxation/conveniencerule.shtml
  - Convenience of the Employer Sourcing Rule FAQ: https://www.nj.gov/treasury/taxation/conveniencerulefaq.shtml

## PA — Pennsylvania **自有**便利规则（与 NJ 的对等规则是两套机制）

- **PA 自有 convenience-of-the-employer 原则**：非居民为 PA 雇主提供的服务，若远程地点仅为员工自身便利、而非"雇主必要（of necessity in the service of the employer）"，该报酬仍归属 PA 来源。属 PA DOR 指引 / 61 Pa. Code §109.8 层面的原则，与 NJ 的对等规则不同。
- 官方来源（PA Personal Income Tax Guide – Gross Compensation，访问 2026-12-15）：https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/papersonalincometaxguide/documents/pitguide_grosscompensation.pdf
- **互惠覆盖的员工除外**：REV-419 所列六州（IN/MD/NJ/OH/VA/WV）居民在 PA 工作，其工资由居民州征税、不走 PA 预扣，故不触发 PA 便利规则；该豁免**仅限州层工资税，不豁免地方 wage tax / EIT**（费城另见 `states/pa/local-overview.md`）。
- 结论要求：跨州问题须分别说明"PA 是否有便利规则"与"NJ 是否有对等规则"，不得用一州替代另一州。

## 其余已覆盖州（须按各州官方现查，勿默认套用 NY/NJ）

- CA、TX、FL、WA、IL、MA、PA：本 Skill **未逐州核实**其是否存在与 NY 同型的便利规则。回答时须：
  1. 明确"本项未在 9 州范围内逐州核实"；
  2. 打开该州税务机关官方页检索 remote work / telecommuting / nonresident sourcing；
  3. 在"仍需核实"中列明该州规则状态。

## 重复征税风险与处理

- **风险**：母州（居民身份、全球课税）与雇主所在州（便利规则主张来源）可能对同一笔工资同时课税。
- **缓解**：外州已纳税抵免（见 `credits-other-state.md`）——但抵免有上限，可能无法完全消除双重税负。
- **建议**：远程办公跨州的高收入个人，评估调整办公地/雇主安排或申请预扣调整，并列"需 CPA 复核"。

## 使用规则

- 必须**分别**核对两州官方来源，绝不把一州规则写成另一州规则。
- NJ 的回答中出现"convenience of employer"属正确（NJ 依母州规则），不得因出现该词而误判为跨州污染。
- 结论须说明适用的是**哪一州**的便利规则，以及是否落在互惠例外内。
