---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 科罗拉多州（CO）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：CO 的 Revenue Online 可办税种含 Individual Income Tax 与 Business Income Tax（官方页面明列），另有预扣税。 | https://tax.colorado.gov/sales-use-tax | A | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：州销售税 + 地方（市/县/特别区）销售税。官方明示 **home rule 城市自征自缴**：SUTS 系统既办州代征销售税，也办 participating home-rule 城市的自征销售税。 | https://tax.colorado.gov/sales-use-tax | A | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：除所得税外，州层另有 Retail Delivery Fee 与 Severance Tax 等；零售配送费按配送笔数计，不并入销售税。 | https://tax.colorado.gov/sales-use-tax | A | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿；销售税许可证（Sales Tax Account/License）归 DOR，需单独申请与续期。 | https://tax.colorado.gov/sales-tax-account-license | A | 2026-12-11 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（Withholding Tax），在 Revenue Online 申报；UI 归州劳动与就业部门，入口以官方现查。 | https://tax.colorado.gov/sales-use-tax | A | 2026-12-11 | 2027-06-11 |
| D1 | CO 个税税率结构（单一）与现行税率 | — | D | 2026-12-11 | 2027-06-11 |
| D2 | CO 州务卿域名（本轮未取得页面） | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
