---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# LA Inventory Log — 实际访问与摘录（阶段 C 试点）

> 只记录本轮实际打开/命中的官方页面；只追加不改写历史。访问日期 2026-12-15。

## 成功命中（含摘录，供 validate_claims.py 的 A 级条件 3 核验）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Individual Income Tax FAQ | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/individual-income-tax | LA 官方 | 2026-12-15 | 官方 FAQ 说明个税申报要点。 |
| What is the sales tax rate in Louisiana? | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/sales-tax/what-is-the-sales-tax-rate-in-louisiana | LA 官方 | 2026-12-15 | 原文：Sales Tax 5.00%（2025-01-01 起）；政治分区（political subdivisions）的销售税在州税之外另加（in addition to），地方税率经 LATA 查询；免税与暂停规定地方可能与州不同。 |
| Businesses | https://revenue.louisiana.gov/businesses | LA 官方 | 2026-12-15 | 官方页说明企业税务实务入口。 |
| Withholding FAQ | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/withholding | LA 官方 | 2026-12-15 | 官方 FAQ 说明雇主预扣。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://www.sos.la.gov | 域名可达但本轮未取得正文（州务卿页） | 只作线索；断言降 C/D，须现场复核 |

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-LA-B1-1-20261217-c6e2b237 | B1-1 | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/sales-tax/what-is-the-sales-tax-rate-in-louisiana | 200 | 2026-12-17T03:13:19+00:00 | `a394b635ef6eb18c…` | Louisiana?, Louisiana Department of Revenue Skip to Main Content An official Louisiana.gov website. |
| EV-LA-A3-20261217-725d34db | A3 | https://revenue.louisiana.gov/businesses | 200 | 2026-12-17T03:13:14+00:00 | `66a7694ae5231c0b…` | Franchise Oil Site Restoration Oil Severance Tax Timber Filing Dates November 2026 Mineral Severance Tax Surface Mining and Reclamation Fee Timber Severance Tax |
| EV-LA-A2-20261217-faeb5e04 | A2 | https://revenue.louisiana.gov/tax-education-and-faqs/faqs/sales-tax/what-is-the-sales-tax-rate-in-louisiana | 200 | 2026-12-17T03:13:06+00:00 | `a394b635ef6eb18c…` | Louisiana?, Louisiana Department of Revenue Skip to Main Content An official Louisiana.gov website. |
