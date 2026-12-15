---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 特拉华州（DE）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：DE 有个人净所得税（Personal Income Tax），DOR 设专门 FAQ 页（申报、退税与常见问题）。 | https://revenue.delaware.gov/personal-income-tax/ | C | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：DE 不对消费者征销售税，取而代之的是对**营业总收入**征收的 Gross Receipts Tax：官方 FAQ 明示该税由卖方缴纳、不由消费者承担，且货物直发州外不征（费率与排除额见 `facts.md` B1）。 | https://revenue.delaware.gov/business/gross-receipts-tax/ | C | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：实体层核心是 Gross Receipts Tax + 州 Business License；两者按活动类型分别定，费率与排除额见 `facts.md` B1 与官方 Tax Tips。 | https://revenue.delaware.gov/tax-tips/ | C | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立归 Division of Corporations（域名已实测可达）；这与税务登记是两条独立流程。 [首页来源，待核正文]| https://corp.delaware.gov | C | 2026-12-11 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（Employer Withholding）；UI 归州劳动部门，入口以官方现查。 | https://revenue.delaware.gov/business/gross-receipts-tax/ | C | 2026-12-11 | 2027-06-11 |
| B1 | Gross Receipts Tax 费率区间与月度/季度排除额区间（按业务活动类型分档）（0.0945%–1.9914%（石油产品另按可变率，最高 2.4218%）；排除额一般 10 万美元/月起，最高 125 万美元） | https://revenue.delaware.gov/business/gross-receipts-tax/ | C | 2026-12-11 | 2027-06-11 |
| D1 | DE 是否完全无地方销售税（本包按“无”使用） | — | D | 2026-12-11 | 2027-06-11 |
| D2 | DE 个税税率结构与现行税率 | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
