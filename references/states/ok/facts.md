---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 俄克拉何马州（OK）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：Oklahoma Tax Commission 设 Individuals 专章（个税申报、退税、抵免）；税率结构按官方现查。 | https://oklahoma.gov/tax/individuals.html | A | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：官方明示：销售税在州层征收外，若交易发生在另征销售税的县或市镇范围内，这些地方税也会叠加适用。 | https://oklahoma.gov/tax/businesses/sales-use-tax.html | A | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：资源开采类另有 Gross Production Tax（按产值）；与销售税、预扣税分属不同申报线。 | https://oklahoma.gov/tax/businesses/withholding.html | A | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿；税务登记（含销售税许可证）归 Tax Commission。 | https://oklahoma.gov/tax/individuals.html | A | 2026-12-11 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（Withholding Tax），Tax Commission 设专章；UI 归州就业保障委员会，入口以官方现查。 | https://oklahoma.gov/tax/businesses/withholding.html | A | 2026-12-11 | 2027-06-11 |
| D1 | OK 是否有地方所得税（本包按“无”使用） | — | D | 2026-12-11 | 2027-06-11 |
| D2 | OK 个税税率结构（分级）与现行税率 | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
