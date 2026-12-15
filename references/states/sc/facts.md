---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 南卡罗来纳州（SC）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：SCDOR 设 Individual Income Tax 专章；税率结构与数值按 SCDOR 现查。 | https://dor.sc.gov/business-income-taxes | C | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：官方公布全州销售税率（数值见 `facts.md` B1）；不同行业与市镇可能叠加地方销售税，逐项列在 Sales & Use Tax Index。 | https://dor.sc.gov/sales-use-tax-index | C | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：SCDOR 设 **Business Income Taxes** 汇总页（含 corporate income tax 等）。**旧版"无 state franchise tax"为否定性存在断言、无官方税种清单支撑，已撤下并降入 D3**；不得据此断言 SC 没有该税。 | https://dor.sc.gov/business-income-taxes | B | 2026-12-15 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿；税务登记归 SCDOR。 | https://dor.sc.gov | C | 2026-12-15 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（Withholding），SCDOR 提供 W-2/1099 上传通道；UI 由州就业机关管理，入口以官方现查。 | https://dor.sc.gov/taxes-tax-types/withholding | C | 2026-12-15 | 2027-06-11 |
| B1 | 南卡全州销售税率 6%（6%） | https://dor.sc.gov/sales-use-tax-index | C | 2026-12-11 | 2027-06-11 |
| D1 | SC 是否有地方所得税（**不得按"无"使用**） | 缺官方税种清单：本轮未取得 SC 地方所得税存废的官方明示页 | D | 2026-12-15 | 2027-06-11 |
| D2 | SC 企业所得税税率与个税税率结构 | — | D | 2026-12-11 | 2027-06-11 |

| D3 | 是否存在州级 franchise tax（否定性存在断言） | 缺官方税种清单：本轮未取得明示存废页；不得写成"无"，只能标待核实 | D | 2026-12-15 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
