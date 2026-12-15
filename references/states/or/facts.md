---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 俄勒冈州（OR）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：OR 有个人所得税且与联邦税基紧密衔接；无一般销售税，故个税是州一般基金主要来源。 | https://www.oregon.gov/dor/programs/individuals/pages/income-tax.aspx | A | 2026-12-15 | 2027-06-15 |
| A2 | 销售与使用税：OR **无一般销售/使用/交易税**（官方明示）；仅对州外购买的新车征 vehicle use tax（上牌前缴纳）。替代性企业税为 Corporate Activity Tax（毛收入税）。 | https://www.oregon.gov/dor/programs/businesses/pages/sales-tax.aspx | A | 2026-12-15 | 2027-06-15 |
| A3 | 企业层税与注册：OR 有 Corporate Activity Tax（对毛收入征收，2020 起）与公司 excise/income tax；地方另有 Portland Business License、Multnomah County BIT 等（见 local-overview）。 | https://www.oregon.gov/dor/programs/businesses/pages/corporate-activity-tax.aspx | A | 2026-12-15 | 2027-06-15 |
| A4 | 实体注册与年度义务：实体注册归 Secretary of State；税务归 Department of Revenue，两条线分开。 | https://sos.oregon.gov/business | C | 2026-12-15 | 2027-06-15 |
| A5 | 预扣与劳动税：有州预扣（withholding）；UI 归 Oregon Employment Department；另有 TriMet/Lane 等交通区 self-employment tax（地方层）。 | https://www.oregon.gov/dor/programs/businesses/pages/withholding.aspx | A | 2026-12-15 | 2027-06-15 |
| D1 | OR CAT 门槛与税率（按 DOR 现查） | — | D | 2026-12-15 | 2027-06-15 |
| D2 | 地方企业税（Portland Business License / Multnomah BIT）的具体规则 | — | D | 2026-12-15 | 2027-06-15 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
