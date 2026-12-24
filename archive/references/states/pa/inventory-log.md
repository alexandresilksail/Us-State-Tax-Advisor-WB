---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# PA Inventory Log — 宾夕法尼亚州实际访问记录

> 只记录本次实际检索/命中的官方页面。失败页与未验证的推测 URL 严禁作来源。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| PA Tax Rates | pa.gov/agencies/revenue/resources/tax-rates | Revenue | ✅ 命中全税种当前税率 |
| File a Business Tax Return | pa.gov/services/revenue/file-a-business-tax-return | Revenue | ✅ 命中（myPATH 税种清单） |
| TeleFile | pa.gov/agencies/revenue/resources/resources-for-businesses/telefile | Revenue | ✅ 命中 |
| Corporate Net Income Tax | pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax | Revenue | ✅ 命中（递减表/税基） |
| Corporation Tax Rates | pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates | Revenue | ✅ 命中 |
| Act 45 of 2025 | pa.gov/.../corporate-net-income-tax/act-45-of-2025 | Revenue | ✅ 命中正文 |
| Make an Inheritance Tax Payment | pa.gov/services/revenue/make-an-inheritance-tax-payment | Revenue | ✅ 命中（机关/折扣） |
| Make a Realty Transfer Tax Payment | pa.gov/services/revenue/make-a-realty-transfer-tax-payment | Revenue | ✅ 命中 |
| Register a Business | pa.gov/services/dos/register-a-business | DOS | ✅ 命中（BCCO/registered office） |
| Department of State — Business | pa.gov/agencies/dos/programs/business | DOS | ✅ 命中（年报/BOI 提示） |
| BCCO | pa.gov/agencies/dos/department-and-offices/bcco | DOS | ✅ 命中 |
| Annual Report Help Guide (PDF) | pa.gov/content/dam/.../2024-annual-report-help-guide.pdf | DOS | ✅ 命中正文 |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| pa.gov（http 链接） | http 协议 | 归一为 https |
| bcutro@pa.gov/agencies/dgs/... | 异常 URL（邮箱前缀） | 仅作线索，不作关键来源 |
| pa.gov/agencies/li UI rate | 未单独深链验证 | UC 主题标导航级，指向 L&I 官方 |
| pa.gov/agencies/treasury UCP | 未单独深链 | UCP 主题标导航级 |

## 跨州污染检查

- 宾州包内 `ny.gov` / businessexpress 域名：0 处。
- 出现的 NYC / LLCTA / MCTMT 等词均在“禁止/隔离”语境。
- 与 NJ 的 reciprocal agreement 属跨州事实，指向官方，未套用 NY 规则。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成宾州州法。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-PA-C3-20261217-30cc4a25 | C3 | https://phila.gov/services/payments-assistance-taxes/ | 200 | 2026-12-17T03:11:51+00:00 | `6ebbaa6b4334f92f…` | assistance & taxes / Services / City of Philadelphia Skip to main content City of Philadelphia An official website of the City of Philadelphia government Here's |
| EV-PA-B1-3-20261217-7eb566d4 | B1-3 | https://www.pa.gov/services/revenue/make-an-inheritance-tax-payment | 200 | 2026-12-17T03:11:45+00:00 | `7ba0259daaf13d60…` | Inheritance Tax Payment / Commonwealth of Pennsylvania Skip to main content Official website Official website of the Commonwealth of Pennsylvania Translate Serv |
| EV-PA-B1-2-20261217-8d72e061 | B1-2 | https://www.pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates | 200 | 2026-12-17T03:11:41+00:00 | `4705aa5d108bda3a…` | Corporation Tax Rates / Department of Revenue / Commonwealth of Pennsylvania Skip to agency navigation Skip to main content Official website Official website of |
| EV-PA-B1-1-20261217-4e465c7a | B1-1 | https://www.pa.gov/agencies/revenue/resources/tax-rates | 200 | 2026-12-17T03:11:35+00:00 | `a1c9aac694e93add…` | Resources Available for Property Tax/Rent Rebate Program Recordatorio: Recursos en Español Disponibles Para el Programa de Reembolso de Impuestos Sobre Bienes I |
| EV-PA-A12-20261217-d266a461 | A12 | https://www.pa.gov/agencies/dos/programs/business | 200 | 2026-12-17T03:11:27+00:00 | `571b5a27c306cf60…` | Agencies Department of State Programs Business Business Learn about forming and registering your business online, and how to complete other types of business fi |
| EV-PA-A11-20261217-e254e0c4 | A11 | https://www.pa.gov/agencies/revenue/resources/tax-rates | 200 | 2026-12-17T03:11:21+00:00 | `a1c9aac694e93add…` | Resources Available for Property Tax/Rent Rebate Program Recordatorio: Recursos en Español Disponibles Para el Programa de Reembolso de Impuestos Sobre Bienes I |
| EV-PA-A5-20261217-fe4509d3 | A5 | https://www.pa.gov/services/revenue/make-a-realty-transfer-tax-payment | 200 | 2026-12-17T03:11:12+00:00 | `20f0e63c5a34d62c…` | Transfer Tax Payment / Commonwealth of Pennsylvania Skip to main content Official website Official website of the Commonwealth of Pennsylvania Translate Service |
| EV-PA-A4-20261217-e8d23779 | A4 | https://www.pa.gov/services/revenue/make-an-inheritance-tax-payment | 200 | 2026-12-17T03:11:07+00:00 | `7ba0259daaf13d60…` | Inheritance Tax Payment / Commonwealth of Pennsylvania Skip to main content Official website Official website of the Commonwealth of Pennsylvania Translate Serv |
| EV-PA-A2-20261217-af26052d | A2 | https://www.pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates | 200 | 2026-12-17T03:11:04+00:00 | `4705aa5d108bda3a…` | Corporation Tax Rates / Department of Revenue / Commonwealth of Pennsylvania Skip to agency navigation Skip to main content Official website Official website of |
| EV-PA-A1-20261217-98a0bab1 | A1 | https://www.pa.gov/agencies/revenue/resources/tax-rates | 200 | 2026-12-17T03:10:58+00:00 | `a1c9aac694e93add…` | Resources Available for Property Tax/Rent Rebate Program Recordatorio: Recursos en Español Disponibles Para el Programa de Reembolso de Impuestos Sobre Bienes I |
