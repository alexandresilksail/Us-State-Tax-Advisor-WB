---
last_verified: "2026-12-16"
review_by: "2027-05-16"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 印第安纳州（IN）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：IN 征州 adjusted gross income tax，并按县加征县所得税；县税率按税年与 Departmental Notice | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | A | 2026-12-16 | 2027-05-16 |
| A2 | 销售与使用税：IN 征州销售与使用税；县可另征 innkeeper's tax、food-and-beverage tax 等地方税种，按具体地点核。 | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties/corporate-sales-tax-history | C | 2026-12-16 | 2027-05-16 |
| A3 | 企业层税与注册：IN 企业层有公司所得税与金融机构税等，实体注册在 SOS；销售税、预扣税与公司税账户经 INTIME 办理。 | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties/corporate-sales-tax-history | C | 2026-12-16 | 2027-05-16 |
| A4 | 实体注册与年度义务：实体设立与年报归 Secretary of State；税务登记与 INTIME 账户归 Department of Revenue。 | https://www.in.gov/sos | C | 2026-12-16 | 2027-05-16 |
| A5 | 预扣与劳动税：IN 预扣包含州税与县税两部分，WH-1 须按县拆分，WH-3 为年度对账；电子申报门槛按官方现查。 | https://www.in.gov/dor/business-tax/withholding-income-tax/filing-a-wh-1 | A | 2026-12-16 | 2027-05-16 |
| B1-1 | IN 个人所得税一般税率（2026 / 2027 税年）（2026 为 2.95%；2027 调整为 2.90%） | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | A | 2026-12-16 | 2027-05-16 |
| B1-2 | IN 县所得税率调整窗口与最新税率来源（县税率可于 1 月与 10 月调整；最新表见 Departmental Notice） | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | A | 2026-12-16 | 2027-05-16 |
| D1 | IN SOS 实体注册页正文未取得，不据此下结论 | — | D | 2026-12-16 | 2027-05-16 |
| D2 | 县所得税具体税率清单按 Departmental Notice | — | D | 2026-12-16 | 2027-05-16 |
| D3 | IN 失业保险机关与工资基数未取得官方正文 | — | D | 2026-12-16 | 2027-05-16 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
