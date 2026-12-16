---
last_verified: "2026-12-16"
review_by: "2027-09-16"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 西弗吉尼亚州（WV）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：WV 征州个人所得税，2026 年经立法全面下调并按官方税率表执行（见 facts B1-1）；与 OH/PA/MD/VA/KY 有工资类报酬互惠，按互惠数据文件逐对核。 | https://tax.wv.gov/Individuals/Pages/PersonalIncomeTaxReductionBill.aspx/ | C | 2026-12-16 | 2027-09-16 |
| A2 | 销售与使用税：WV 合并销售与使用税含州与地方组件；部分市镇的特殊区 excise tax 替代销售税，具体税率按官方现查。 | http://tax.wv.gov/BUSINESS/SALESANDUSETAX/Pages/SalesAndUseTax.aspx | C | 2026-12-16 | 2027-09-16 |
| A3 | 企业层税与注册：WV 企业层有公司净所得税、穿透实体税与 BOT；TSD 100 为官方商务税综合指南，实体注册另归 Secretary of State。 | http://tax.wv.gov/Documents/TSD/tsd100.pdf | C | 2026-12-16 | 2027-09-16 |
| A4 | 实体注册与年度义务：实体设立与年报归 Secretary of State；税务登记、MyTaxes 账户与 CST/IT 申报归 State Tax Department。 | https://sos.wv.gov | C | 2026-12-16 | 2027-09-16 |
| A5 | 预扣与劳动税：WV 雇主预扣须于次月 15 日前缴纳并按季申报 IT-101Q；自 2027 税年起 W-2 等信息申报通过 IRIS 提交。 | https://tax.wv.gov/Business/Withholding/Pages/WithholdingTaxForms.aspx | C | 2026-12-16 | 2027-09-16 |
| B1-1 | WV 2026 个人所得税调整后最低档税率（2.11%（2026 年立法下调后，税率表按官方页现查）） | https://tax.wv.gov/Individuals/Pages/PersonalIncomeTaxReductionBill.aspx/ | C | 2026-12-16 | 2027-09-16 |
| B1-2 | WV 州销售税率（不含地方组件）（6%（TSD 100 官方指南）） | http://tax.wv.gov/Documents/TSD/tsd100.pdf | C | 2026-12-16 | 2027-09-16 |
| D1 | WV 核心页 WebFetch 直连失败，正文来自缓存，须现场复核 | — | D | 2026-12-16 | 2027-09-16 |
| D2 | BOT 适用市镇清单与费率按各市官方现查 | — | D | 2026-12-16 | 2027-09-16 |
| D3 | 地方销售税叠加细节与 Secretary of State 注册页未取得正文 | — | D | 2026-12-16 | 2027-09-16 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
