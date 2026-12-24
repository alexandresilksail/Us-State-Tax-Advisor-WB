---
last_verified: 2026-12-15
review_by: 2027-06-15
watch: "互惠州对的存废、表格号变更、范围调整（尤其 PA 的六州清单与 IL 的四州清单）；新增辖区登记后须同步复核 data/reciprocity.yaml 的 jurisdictions 覆盖"
---

# Interstate — Reciprocity（互惠税收协定）

本文件**只写通用规则**。具体的州对、适用范围、官方表格与两州各自来源，全部在
`data/reciprocity.yaml`（单一数据源，覆盖 `jurisdictions.yaml` 全部辖区）。州包只引用本文件与该 YAML，不得各自手写"哪些州之间有互惠"或"哪些州之间无互惠"。

## 谁说了算

1. **查表顺序**：先读 `data/reciprocity.yaml` 的 `pairs`（已知州对）与该辖区的 `jurisdictions[code]`（状态 + 来源）。
2. `status: known_pairs` → 引用该州对的 `scope` / `forms` / `sources`；`verified: false` 的一侧必须标"待核实"。
3. `status: unknown` → **不得写成"无互惠"**。否定性存在断言（"两州之间没有互惠协定"）必须有官方税种清单或互惠协定清单作证据；没有就只能是"未核实"，回答列入"仍需核实"并指向官方机关。
4. 新增辖区登记进注册表后，必须同步在该 YAML 的 `jurisdictions` 补一条；缺失即为机检失败项。

## 通用规则（不随州对变化）

- **范围以明文为准**：互惠通常**只覆盖工资类报酬（compensation subject to employer withholding）**。自雇所得、租金、利息、财产出售利得等超出明文范围的其他所得，仍须向来源州申报非居民税；不要因为存在互惠就整体豁免。
- **两州各自举证**：任何互惠结论必须**同时引用两州各自的官方来源**，不得用一州文件代替另一州。YAML 中 `sources` 必须两侧齐备，缺一侧即 `verified: false`。
- **表格是执行层**：雇主停止预扣须雇员提交居民州规定的声明表（如 PA 侧 REV-419/419EX、NJ 侧 NJ-165、IA 侧 44-016 等，具体以 YAML `forms` 为准）。表格号按税年现查，禁止凭记忆填写。
- **州层与地方层分离**：个人所得税的州层互惠**不自动豁免地方工资税 / 地方所得税**。宾州居民的 NJ 互惠不豁免费城 Wage Tax 等地方层；地方层按具体市镇规则单独判定。
- **便利规则是另一层**：互惠协定与"雇主便利规则（convenience of the employer）"是两个不同机制。NJ 依 P.L.2023 c.125 的**对等性便利规则**与 reciprocity 的互动见 `remote-work-sourcing.md`；不得把便利规则写成工资互惠的一部分。
- **误扣的救济**：已被对方州误扣的，通常申报该州非居民税申请退税；是否能在本州抵免按本州规则，不得混用两种救济。

## 使用与核验

- 机检：`python evals/scripts/validate_output.py answer.md --state X,Y`（跨州回答必须显式声明两侧；来源须落在两州白名单或 interstate 非州属来源）。
- 盲审：涉及互惠的结论属高风险跨州事实，按 `evals/BLIND_REVIEW.md` 抽验，重点看"两侧来源是否齐备"与"是否误扩范围到非工资所得"。
- 访问日期：YAML 每条来源按 `meta.verified_date` 记录；结论输出时仍须现场重开并记录当日访问日。
