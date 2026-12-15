---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 路易斯安那州（LA）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：LA 有个税（含州与部分 parish 的地方层结构须按纳税人所在地核）；本包核心差异在教区（parish）层级的销售税叠加。 | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/individual-income-tax | A | 2026-12-15 | 2027-06-15 |
| A2 | 销售与使用税：LA 州销售税率（数值见 facts.md B 类）；**政治分区（含 parish）在州税之外另征销售税并叠加**——官方明示地方税是附加的，具体组合按地址与 LATA 查询。 | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/sales-tax/what-is-the-sales-tax-rate-in-louisiana | A | 2026-12-15 | 2027-06-15 |
| A3 | 企业层税与注册：LA 企业层有公司所得税与 franchise tax；销售税由州与 parish 分层征收，须分别申报。 | https://revenue.louisiana.gov/businesses | A | 2026-12-15 | 2027-06-15 |
| A4 | 实体注册与年度义务：实体注册归 Secretary of State；税务归 Department of Revenue，两条线分开。 | https://www.sos.la.gov | C | 2026-12-15 | 2027-06-15 |
| A5 | 预扣与劳动税：有州预扣；UI 归 Louisiana Workforce Commission。 | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/withholding | A | 2026-12-15 | 2027-06-15 |
| B1-1 | LA 州销售税率（5.00%） | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/sales-tax/what-is-the-sales-tax-rate-in-louisiana | A | 2026-12-15 | 2027-06-15 |
| D1 | 各 parish 的地方销售税率与组合（按 LATA 现查） | — | D | 2026-12-15 | 2027-06-15 |
| D2 | LA franchise tax 的税基与废止状态（本包不作结论，待官方清单） | — | D | 2026-12-15 | 2027-06-15 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
