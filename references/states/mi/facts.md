---
last_verified: "2026-12-16"
review_by: "2027-06-16"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 密歇根州（MI）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：MI 征州个人所得税，税率按税年现查（见 facts B1-1）；底特律等市另有市所得税，与州层分开申报。 | https://www.michigan.gov/taxes/iit/tax-guidance/tax-year-info/tax-year-2025-guidance | A | 2026-12-16 | 2027-06-16 |
| A2 | 销售与使用税：MI 征州销售与使用税；官方页明示市与地方单位不得加征销售税或使用税，故本州地方层不含销售税组件；税率按税年现查。 | https://www.michigan.gov/taxes/business-taxes/sales-use-tax | A | 2026-12-16 | 2027-06-16 |
| A3 | 企业层税与注册：MI 企业层有公司所得税（CIT）与穿透实体税，旧 Michigan Business Tax 不再对新纳税人适用；销售税许可须单独登记，实体注册在 LARA。 | https://www.michigan.gov/taxes/mitreasuryeservices | C | 2026-12-16 | 2027-06-16 |
| A4 | 实体注册与年度义务：实体设立与年报归 LARA；税务登记、销售税许可与预扣账户归 Treasury，两条线分开。 | https://www.michigan.gov/lara | C | 2026-12-16 | 2027-06-16 |
| A5 | 预扣与劳动税：MI 有州预扣税，失业保险由 Unemployment Insurance Agency 另管；预扣税表按税年更新。 | https://www.michigan.gov/taxes | C | 2026-12-16 | 2027-06-16 |
| B1-1 | MI 个人所得税一般税率（2025 税年）（4.25%） | https://www.michigan.gov/taxes/iit/tax-guidance/tax-year-info/tax-year-2025-guidance | A | 2026-12-16 | 2027-06-16 |
| B1-2 | MI 销售税与使用税税率及地方加征禁止（一般 6%；住宅用电/天然气/家庭燃料 4%；市与地方单位不得征收销售税或使用税） | https://www.michigan.gov/taxes/business-taxes/sales-use-tax | A | 2026-12-16 | 2027-06-16 |
| D1 | LARA 实体注册与年报页正文未取得，不能据首页下结论 | — | D | 2026-12-16 | 2027-06-16 |
| D2 | Treasury 预扣专章页未取得，预扣税率与申报频率按官方现查 | — | D | 2026-12-16 | 2027-06-16 |
| D3 | 底特律市所得税的具体适用市镇与费率按当地官方现查 | — | D | 2026-12-16 | 2027-06-16 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
