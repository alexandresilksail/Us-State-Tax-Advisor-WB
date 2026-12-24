---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# NJ Inventory Log — 新泽西州实际访问记录

> 只记录本次实际检索/命中的官方页面。失败页与未验证的推测 URL 严禁作来源。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| Division of Taxation FAQs | nj.gov/treasury/taxation/njfaqs.shtml | Taxation | ✅ 命中全税种 FAQ 索引 |
| NJ Taxation Home | nj.gov/taxation/ | Taxation | ✅ 命中 news / tax types |
| Employer Payroll Tax | nj.gov/treasury/taxation/businesses/payroll/index.shtml | Taxation | ✅ 命中 |
| Payroll Tax Filing Info | nj.gov/treasury/taxation/businesses/payroll/payroll-filinginfo.shtml | Taxation | ✅ 命中（Convenience / PA-NJ reciprocal） |
| Property Tax Relief | nj.gov/taxation/ptr/ptr/br1.shtml | Taxation | ✅ 命中（ANCHOR / Stay NJ） |
| Inheritance Tax Rates | nj.gov/treasury/taxation/inheritance-estate/tax-rates.shtml | Taxation | ✅ 命中 |
| Inheritance and Estate Tax | nj.gov/treasury/taxation/inheritance-estate/inheritance.shtml | Taxation | ✅ 命中（estate 取消） |
| Realty Transfer Fees FAQ | nj.gov/treasury/taxation/lpt/rtffaqs.shtml | Taxation | ✅ 命中 |
| DORES Form/Register Business | nj.gov/njbgs/swdev.shtml | DORES | ✅ 命中完整服务清单 |
| DORES Copies of Entity Documents | nj.gov/treasury/revenue/copiesentities.shtml | DORES | ✅ 命中 |
| NJ Treasury Business Services | nj.gov/treasury/business.shtml | Treasury | ✅ 命中 |
| DORES Public Records Guide | nj.gov/treasury/revenue/guiderequest.shtml | DORES | ✅ 命中 |
| Public Records Filing PDF | nj.gov/treasury/revenue/pdf/NJ_Public_Records_Filing.pdf | DORES | ✅ 命中正文 |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| nj.gov/treasury/taxation//...（重复斜杠） | URL 含 `//` | 归一为干净路径 |
| nj.gov/taxation///inheritance-estate/... | 三重斜杠变体 | 归一为单一路径 |
| nj.gov/labor UI rate | 未单独深链验证 | UI 主题标导航级，指向 DOL 官方 |
| nj.gov/treasury unclaimed property | 未单独深链 | UCP 主题标导航级 |

## 跨州污染检查

- 新州包内 `ny.gov` / businessexpress 域名：0 处。
- “Convenience of the Employer” 在新州语境为 NJ 官方规则（见 payroll filing info），非套用纽约规则；回答须指向 NJ 官方。
- 出现的 NYC / LLCTA / MCTMT 等词均在“禁止/隔离”语境。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成新州州法。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-NJ-B1-2-20261217-354786e0 | B1-2 | https://www.nj.gov/treasury/taxation/inheritance-estate/inheritance.shtml | 200 | 2026-12-17T03:36:19+00:00 | `4c8229eea74d6a93…` | Inheritance and Estate Tax Back to top Official Site of The State of New Jersey Governor Mikie Sherrill • Lt. |
| EV-NJ-B1-1-20261217-76a22589 | B1-1 | https://www.nj.gov/treasury/taxation/inheritance-estate/tax-rates.shtml | 200 | 2026-12-17T03:36:13+00:00 | `cf1bd77f7fc00b94…` | Inheritance Tax Waiver Get Help and Support Frequently Asked Questions Office of the Taxpayer Advocate Tax Resources Events and Community Relations Schedule an  |
| EV-NJ-A10-20261217-16c8c123 | A10 | https://www.nj.gov/treasury/taxation/businesses/payroll/index.shtml | 200 | 2026-12-17T03:36:06+00:00 | `f178d3b717f8a11e…` | Businesses Employer Payroll Tax Employer Payroll Tax File and Pay File your employer payroll return and make payments. |
| EV-NJ-A8-20261217-0f8d1627 | A8 | https://www.nj.gov/treasury/taxation/lpt/rtffaqs.shtml | 200 | 2026-12-17T03:36:02+00:00 | `7c58faff27181169…` | Treasury Treasury Divisions/Agencies Legal Notices Press Releases Media Media Toolkits Videos Treasury Explains Celebrating Treasury's Semiquincentennial Job Op |
| EV-NJ-A7-20261217-ef0411c5 | A7 | https://www.nj.gov/taxation/ | 200 | 2026-12-17T03:35:56+00:00 | `507486d8eaeb8c22…` | Taxation Back to top Official Site of The State of New Jersey Governor Mikie Sherrill • Lt. |
| EV-NJ-A4-20261217-4f2f4056 | A4 | https://www.nj.gov/treasury/taxation/inheritance-estate/inheritance.shtml | 200 | 2026-12-17T03:35:49+00:00 | `4c8229eea74d6a93…` | Inheritance and Estate Tax Back to top Official Site of The State of New Jersey Governor Mikie Sherrill • Lt. |
