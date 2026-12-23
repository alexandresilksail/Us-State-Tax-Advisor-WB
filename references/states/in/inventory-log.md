---
last_verified: "2026-12-16"
review_by: "2027-05-16"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# IN Inventory Log — 实际访问与摘录（阶段 C 第一批）

> 访问日期 2026-12-16。只追加不改写历史。

## 实际打开（正文已取得，可作 A 级）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Rates, Fees & Penalties | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | Indiana DOR | 2026-12-16 | 原文：The Indiana Individual adjusted gross income tax rate for 2026 is 2.95% and will adjust in 2027 to 2.90%. County income tax rates may be adjusted in January and October. |
| Withholding: WH-1 | https://www.in.gov/dor/business-tax/withholding-income-tax/filing-a-wh-1 | Indiana DOR | 2026-12-16 | 原文：The WH-1 is the Indiana Withholding Tax Form and is required for any business that is withholding taxes from its employees... county breakdown... INTIME. |

## 搜索引擎缓存的官方页（未直连取得正文，不得作 A 级）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Corporate and sales tax rates | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties/corporate-sales-tax-history | Indiana DOR | 2026-12-16 | 缓存正文为公司与销售税历史税率入口；未直连打开。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://www.in.gov/sos | 实体注册机关页未取得正文 | A4 降 C |
| https://secure.in.gov/dor/business-tax/withholding-income-tax/wh-3w-2-withholding-tax-electronic-filing | 搜索命中但本轮未打开 | 只作线索，不作结论来源 |

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-IN-B1-2-20261217-5a2e8d71 | B1-2 | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | 200 | 2026-12-17T03:13:00+00:00 | `d2405c56ecdadc7d…` | Resources Toggle submenu DOR Online Services Toggle submenu INTIME INfreefile Get More Time to File Payments and Billing Guides and Manual Library Tax Library F |
| EV-IN-B1-1-20261217-d3afd04a | B1-1 | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | 200 | 2026-12-17T03:12:51+00:00 | `d2405c56ecdadc7d…` | Resources Toggle submenu DOR Online Services Toggle submenu INTIME INfreefile Get More Time to File Payments and Billing Guides and Manual Library Tax Library F |
| EV-IN-A5-20261217-1b138c0f | A5 | https://www.in.gov/dor/business-tax/withholding-income-tax/filing-a-wh-1 | 200 | 2026-12-17T03:12:41+00:00 | `7ae9d42b56cd008d…` | Withholding: WH-1 Skip to main content An official website of the Indiana State Government Language Translation Governor Mike Braun MENU Indiana Department of R |
| EV-IN-A1-20261217-0da3fa8b | A1 | https://www.in.gov/dor/resources/tax-rates-and-reports/rates-fees-and-penalties?3959a8b4_page=3 | 200 | 2026-12-17T03:12:25+00:00 | `d2405c56ecdadc7d…` | adjusted gross income tax rate for 2026 is 2.95% and will adjust in 2027 to 2.90% . |
