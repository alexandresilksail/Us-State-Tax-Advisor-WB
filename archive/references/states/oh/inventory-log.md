---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# OH Inventory Log — 实际访问与摘录（阶段 C 试点）

> 只记录本轮实际打开/命中的官方页面；只追加不改写历史。访问日期 2026-12-15。

## 成功命中（含摘录，供 validate_claims.py 的 A 级条件 3 核验）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Ohio Individual Income Tax | https://tax.ohio.gov/individual/income-and-withholding/ohio-individual-income-tax | OH 官方 | 2026-12-15 | 官方页说明 Ohio 对个人所得征税，并提供预扣与申报指引。 |
| Sales and Use Tax | https://tax.ohio.gov/business/sales-and-use-tax | OH 官方 | 2026-12-15 | 官方页说明州销售与使用税登记、申报与地方组件。 |
| Commercial Activity Tax (CAT) | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | OH 官方 | 2026-12-15 | 原文：CAT is an annual tax imposed on the privilege of doing business in Ohio, based on total sales and services; 2025 and forward: businesses with more than $6 million Ohio TGR pay CAT; rate .26% (.0026); Annual Minimum Tax 自 2024 起取消；CAT cannot be separately billed。（页面更新 2025-09-03） |
| Ohio Withholding | https://tax.ohio.gov/individual/income-and-withholding/withholding | OH 官方 | 2026-12-15 | 官方页说明州预扣登记与申报义务。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| — | 本轮四核心主题页均取得正文；市镇清单页未逐一打开 | 只作线索；断言降 C/D，须现场复核 |

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-OH-B1-2-20261217-ee27b083 | B1-2 | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | 200 | 2026-12-17T03:14:18+00:00 | `e885aeabd19804f7…` | Commercial Activity Tax (CAT) IBM WebSphere Portal An official State of Ohio site. |
| EV-OH-B1-1-20261217-ab6f225f | B1-1 | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | 200 | 2026-12-17T03:14:09+00:00 | `e885aeabd19804f7…` | Commercial Activity Tax (CAT) IBM WebSphere Portal An official State of Ohio site. |
| EV-OH-A3-20261217-eee66f1f | A3 | https://tax.ohio.gov/business/ohio-business-taxes/commercial-activities/commercial-activities | 200 | 2026-12-17T03:14:00+00:00 | `e885aeabd19804f7…` | Commercial Activity Tax (CAT) IBM WebSphere Portal An official State of Ohio site. |
| EV-OH-A2-20261217-10808e0a | A2 | https://tax.ohio.gov/business/sales-and-use-tax | 200 | 2026-12-17T03:13:53+00:00 | `819f45c18358e4f1…` | Businesses Resources for Government Resources for Professionals Resources for Researchers Help Center Search About Forms top-help odx-helplink-label top-search  |
