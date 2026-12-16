---
last_verified: "2026-12-16"
review_by: "2027-09-16"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# WV Inventory Log — 实际访问与摘录（阶段 C 第一批）

> 访问日期 2026-12-16。WV 官方页 WebFetch 均返回 `fetch failed`，以下正文全部来自搜索引擎缓存的官方页，须现场复核；本州本批无 A 级断言。

## 搜索引擎缓存的官方页（未直连取得正文，不得作 A 级）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| 2026 Income Tax Rate Cut | https://tax.wv.gov/Individuals/Pages/PersonalIncomeTaxReductionBill.aspx/ | West Virginia Tax Division | 2026-12-16 | 缓存原文：SB 392 于 2026-03-31 签署，2026-06-12 生效，5% 减税追溯至 2026-01-01；调整后最低档 2.11%。 |
| Sales and Use Tax | http://tax.wv.gov/BUSINESS/SALESANDUSETAX/Pages/SalesAndUseTax.aspx | West Virginia Tax Division | 2026-12-16 | 缓存原文：Combined Sales and Use Tax includes both State and Local Sales and Use Tax；特殊区 excise tax 替代销售税；2025-04-07 起取消年度加速付款。 |
| TSD 100 Business Taxes | http://tax.wv.gov/Documents/TSD/tsd100.pdf | West Virginia Tax Division | 2026-12-16 | 缓存原文：State sales tax rate is 6%；雇主预扣须于次月 15 日前汇缴；年终结账表 WV/IT-103。 |
| Withholding Tax Forms | https://tax.wv.gov/Business/Withholding/Pages/WithholdingTaxForms.aspx | West Virginia Tax Division | 2026-12-16 | 缓存正文：IT-101Q 季度申报、IT-101A 年度汇总；2027 税年起 W-2 通过 IRIS 提交。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://tax.wv.gov/Individuals/Pages/PersonalIncomeTaxReductionBill.aspx/ | WebFetch 直连失败 | 正文来自缓存，断言降 C |
| http://tax.wv.gov/BUSINESS/SALESANDUSETAX/Pages/SalesAndUseTax.aspx | WebFetch 直连失败 | 正文来自缓存，断言降 C |
| https://sos.wv.gov | 实体注册机关页未取得正文 | A4 降 C |
