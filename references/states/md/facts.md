---
last_verified: "2026-12-11"
review_by: "2027-09-15"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 马里兰州（MD）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：Comptroller 设 Individuals 专章（个税申报、PTE 申报、预扣）；另有县/市地方所得税，税率由各地方自定，须逐地核。 | https://www.marylandtaxes.gov/individuals/tax-services.html | C | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：Comptroller 设 Sales and Use Tax 专章（含酒精税等分项）；州级销售税，无地方销售税组件。 | https://www.marylandtaxes.gov/businesses/tax-services.html | C | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：实体层有 PTE 选择（穿透实体在实体层申报），与个税申报相互影响；须按 Comptroller 的 PTE 指引处理。 | https://www.marylandtaxes.gov/individuals/tax-services.html | C | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归 SDAT（域名本轮被 CDN 拦截，未取得页面内容）；税务登记归 Comptroller。 [首页来源，待核正文]| https://www.marylandtaxes.gov | C | 2026-12-15 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（Withholding），Comptroller 提供月度/季度/季节性/年度申报；UI 归州劳动部门，入口以官方现查。 | https://www.marylandtaxes.gov/businesses/tax-services.html | C | 2026-12-11 | 2027-06-11 |
| D1 | MD 县/市地方所得税的官方页面（本轮 404，断言按 tier D 处理） | — | D | 2026-12-11 | 2027-06-11 |
| D2 | MD 个税税率结构与现行税率 | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
