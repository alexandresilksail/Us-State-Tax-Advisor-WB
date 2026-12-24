# v5 facts 草稿（仅作 V2.0 研究线索）
#
# 状态：未经证明，不得直接复用。
# 说明：本文件由 V1.0 迁移任务从 v5 名片原样摘录的 facts 块生成，
#       其中 value 判定、否定性判断、SST 与便利规则结论均未按 V1.0 规则核验，
#       且 51 项 sst 事实的来源域名不在允许清单内。
#       V1.0 名片已移除全部 facts 字段；这些内容归入 V2.0，届时须重新取证。
# 迁移日期：2026-12-24

```
facts:
  income_tax: {value: other, url: https://sos.idaho.gov/ucc/, anchor: state income tax, checked: 2026-12-24, negative: false, reviewed: }
  sales_tax: {value: other, url: https://legislature.idaho.gov/legislative-directory-order-form-non-tax-exempt/, anchor: Sales Tax, checked: 2026-12-24, negative: false, reviewed: }
  business_taxes_index: {value: other, url: https://sos.idaho.gov/business-forms/, anchor: Business Filings, checked: 2026-12-24, negative: false, reviewed: }
  local_layer: {value: city, url: https://tax.idaho.gov/taxes/sales-use/sales-tax/local-sales-tax/city-sales-tax/, anchor: City Sales Taxes, checked: 2026-12-24, negative: false, reviewed: }
  convenience_rule: {value: none, url: https://sos.idaho.gov/business-resources/business-faq/, anchor: withholding, checked: 2026-12-24, negative: true, reviewed: 2026-12-24}
  sst: {value: none, url: https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs, anchor: Streamlined Full Member States, checked: 2026-12-24, negative: true, reviewed: 2026-12-24}
```
