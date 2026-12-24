---
last_verified: "2026-12-16"
review_by: "2027-06-16"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# MI Inventory Log — 实际访问与摘录（阶段 C 第一批）

> 访问日期 2026-12-16。只追加不改写历史。标注"实际打开"的页满足 A 级条件 3；标注"缓存"或"未取得正文"的页不得作 A 级。

## 实际打开（正文已取得，可作 A 级）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Tax Year 2025 Information | https://www.michigan.gov/taxes/iit/tax-guidance/tax-year-info/tax-year-2025-guidance | Michigan Treasury | 2026-12-16 | 原文：Tax Rate 4.25%；Personal Exemption Amount $5,800；页面为税年专页，非首页。 |
| Sales and Use Taxes | https://www.michigan.gov/taxes/business-taxes/sales-use-tax | Michigan Treasury | 2026-12-16 | 原文：Michigan does not allow city or local units to impose sales tax. / ...to impose use tax. 一般税率 6%，住宅用电与家庭燃料 4%。 |

## 搜索引擎缓存的官方页（未直连取得正文，不得作 A 级）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Michigan Treasury eServices | https://www.michigan.gov/taxes/mitreasuryeservices | Michigan Treasury | 2026-12-16 | 缓存正文列有 Corporate Income Tax、Flow-Through Entity Tax、New Business Registration 等税种入口；未直连打开。 |
| Michigan Treasury Taxes | https://www.michigan.gov/taxes | Michigan Treasury | 2026-12-16 | 缓存正文列有 Withholding Tax 入口；属总览页，非预扣专章。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://www.michigan.gov/lara | 实体注册机关页未取得正文 | A4 降 C；引用前须人工打开确认 |

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-MI-B1-2-20261217-36d4ef56 | B1-2 | https://www.michigan.gov/taxes/business-taxes/sales-use-tax | 200 | 2026-12-17T03:13:47+00:00 | `075e24841b725b24…` | Business Taxes City Taxes Collections/Audits/Appeals Property Tax Reports and Legal Contact Us Languages Individual Income Tax Go to Individual Income Tax News  |
| EV-MI-B1-1-20261217-b537fb96 | B1-1 | https://www.michigan.gov/taxes/iit/tax-guidance/tax-year-info/tax-year-2025-guidance | 200 | 2026-12-17T03:13:39+00:00 | `42397d7388fb1e4a…` | Guidance Resolve an Issue Taxpayer Resources and Help Contact Us Michigan Treasury eServices Forms and Instructions Tax Professionals: Resources Disclosure Requ |
| EV-MI-A2-20261217-101be514 | A2 | https://www.michigan.gov/taxes/business-taxes/sales-use-tax | 200 | 2026-12-17T03:13:32+00:00 | `075e24841b725b24…` | Business Taxes City Taxes Collections/Audits/Appeals Property Tax Reports and Legal Contact Us Languages Individual Income Tax Go to Individual Income Tax News  |
| EV-MI-A1-20261217-710acb38 | A1 | https://www.michigan.gov/taxes/iit/tax-guidance/tax-year-info/tax-year-2025-guidance | 200 | 2026-12-17T03:13:24+00:00 | `42397d7388fb1e4a…` | Guidance Resolve an Issue Taxpayer Resources and Help Contact Us Michigan Treasury eServices Forms and Instructions Tax Professionals: Resources Disclosure Requ |
