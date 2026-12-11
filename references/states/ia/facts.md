---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 艾奥瓦州（IA）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：IDR 设 Individual Income Tax 指引专章；税率结构与数值按官方现查。 | https://tax.iowa.gov/taxes/tax-guidance/individual-income-tax | A | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：州销售税之外，市/县可经本地公投开征 **Local Option Sales Tax**（地方选择销售税），属地方层、非州统一税率。 | https://tax.iowa.gov/resources/local-government | A | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：企业层以企业所得税为主；无州级 franchise tax 的独立表述（回答前复核官方税种清单）。 | https://tax.iowa.gov/taxes/tax-guidance/individual-income-tax | A | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿；税务登记归 IDR（GovConnectIowa 门户）。 | https://tax.iowa.gov | A | 2026-12-11 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税，IDR 每年发布预扣计算公式与税表（官方新闻可见）；UI 归州劳动力发展部门，入口以官方现查。 | https://tax.iowa.gov/taxes/tax-guidance/individual-income-tax | A | 2026-12-11 | 2027-06-11 |
| D1 | IA 是否有地方所得税（本包按“无”使用） | — | D | 2026-12-11 | 2027-06-11 |
| D2 | IA 个税税率结构与现行税率 | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
