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
  income_tax: {value: other, url: https://www.tn.gov/content/tn/workforce/unemployment/unemployment-records-redirect/1099-g-tax-information.html, anchor: income tax, checked: 2026-12-24, negative: false, reviewed: }
  sales_tax: {value: other, url: https://www.tn.gov/revenue/events/2027/1/20/1-20-2027---sales---use-tax-due-date---annual-filers--period-1-1-2026-12-31-2026.html, anchor: Sales and Use Tax, checked: 2026-12-24, negative: false, reviewed: }
  business_taxes_index: {value: other, url: https://www.tn.gov/revenue/news/2026/12/22/free-webinar-december-29--business-changes-and-tax-accounts-.html, anchor: taxes and fees, checked: 2026-12-24, negative: false, reviewed: }
  local_layer: {value: other, url: https://www.tn.gov/revenue/news/2026/12/8/important-notice--change-of-local-tax-rate--moore-county.html, anchor: Local Tax, checked: 2026-12-24, negative: false, reviewed: }
  convenience_rule: {value: none, url: https://www.tn.gov/revenue/events/2027/1/15/1-15-2027---franchise---excise-tax-due-date---annual-filers--with-fiscal-ye-9-30-2026.html, anchor: Taxes, checked: 2026-12-24, negative: true, reviewed: 2026-12-24}
  sst: {value: associate, url: https://www.streamlinedsalestax.org/for-businesses/sales-tax-registration-sstrs, anchor: Associate Member States, checked: 2026-12-24, negative: false, reviewed: }
```
