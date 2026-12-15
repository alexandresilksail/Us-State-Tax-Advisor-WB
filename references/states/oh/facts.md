---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 俄亥俄州（OH）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：OH 征州个人所得税，并按 Municipal Income Tax 由 600+ 市/村另征市级所得税（ORC 718）；市级税基与申报与州层分开。 | https://tax.ohio.gov/individual/income-and-withholding/ohio-individual-income-tax | A | 2026-12-15 | 2027-06-15 |
| A2 | 销售与使用税：OH 有州销售与使用税，市/县可另征地方销售税（组合按地址查）；CAT 是对营业总收入征收的另一税种，不是销售税。 | https://tax.ohio.gov/business/sales-and-use-tax | A | 2026-12-15 | 2027-06-15 |
| A3 | 企业层税与注册：OH 企业层核心是 CAT（对 Ohio Taxable Gross Receipts 征收，门槛与税率见 facts.md B 类（按税年现查）），并叠加公司所得税（CTHT）与市级所得税。CAT 不是销售税、不可向客户单独转嫁。 | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | A | 2026-12-15 | 2027-06-15 |
| A4 | 实体注册与年度义务：实体设立与年报归 Secretary of State；税务登记与 CAT/CTHT 归 Department of Taxation，两条线分开。 | https://ohio.gov/business | C | 2026-12-15 | 2027-06-15 |
| A5 | 预扣与劳动税：有州预扣与市级所得税预扣；UI 归 Ohio Department of Job and Family Services 的 Office of Unemployment Insurance Operations。 | https://tax.ohio.gov/individual/income-and-withholding/withholding | A | 2026-12-15 | 2027-06-15 |
| B1-1 | CAT 税率按 Ohio Taxable Gross Receipts 计（0.26% (.0026)） | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | A | 2026-12-15 | 2027-06-15 |
| B1-2 | CAT 起征门槛（Ohio TGR）（2024 起 300 万美元；2025 及以后 600 万美元） | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | A | 2026-12-15 | 2027-06-15 |
| D1 | 市级所得税的具体市镇清单与费率（按 thefinder.tax.ohio.gov 现查） | — | D | 2026-12-15 | 2027-06-15 |
| D2 | CAT 的 2025 HB 96 立法细节（免税额/最低税变化，本包只登记门槛与税率） | — | D | 2026-12-15 | 2027-06-15 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
