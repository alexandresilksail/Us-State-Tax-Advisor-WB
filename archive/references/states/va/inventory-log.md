---
last_verified: "2026-12-16"
review_by: "2027-06-20"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# VA Inventory Log — 实际访问与摘录（阶段 C 第一批）

> 访问日期 2026-12-16。VA 官方页 WebFetch 均返回 `fetch failed`，以下正文全部来自搜索引擎缓存的官方页，须现场复核；本州本批无 A 级断言。

## 搜索引擎缓存的官方页（未直连取得正文，不得作 A 级）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Forms & Instructions | https://www.tax.virginia.gov/forms/?search=763&year=All&category=1&page=1 | Virginia Tax | 2026-12-16 | 缓存正文列有 Individual Income Tax、Reciprocity、Residency Status 等导航项；属表单检索页。 |
| eForms | https://www.tax.virginia.gov/eforms | Virginia Tax | 2026-12-16 | 缓存正文列有 ST-1 Retail Sales and Use Tax Return、VA-5/VA-6 Withholding、500CP Corporate 等电子表格。 |
| Employer Withholding Guide | https://prd-tax.virginiainteractive.org/sites/default/files/vatax-pdf/employer-withholding-instructions.pdf | Virginia Tax | 2026-12-16 | 缓存原文：You must have a Virginia withholding account if you have an employee who is earning income while in Virginia；VA-6 与 W-2/1099 due date January 31；2026-08-01 起税务与 VEC 账户不再互联（官网新闻）。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://www.tax.virginia.gov/reciprocity | WebFetch 直连失败 | 页面存在性未确认；只作线索，互惠结论改引 interstate/data/reciprocity.yaml |
| https://www.scc.virginia.gov | 实体注册机关页未取得正文 | A4 降 C |
| https://tax.virginia.gov/home | 官方首页，主题不专属 | 不用于断言来源 |
