---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# MA Inventory Log — 马萨诸塞州实际访问记录

> 只记录本次实际检索/命中的官方页面。失败页与未验证的推测 URL 严禁作来源。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| MA DOR Home | mass.gov/orgs/massachusetts-department-of-revenue | DOR | ✅ 命中 |
| MA Tax Rates | mass.gov/service-details/massachusetts-tax-rates | DOR | ✅ 命中（含 surtax/deeds/room） |
| Business Taxes | mass.gov/guides/business-taxes | DOR | ✅ 命中正文 |
| Employer Tax Obligations | mass.gov/guides/employer-tax-obligations | DOR | ✅ 命中（DUA/DIA/PFML） |
| DOR Withholding Tax Forms | mass.gov/lists/dor-withholding-tax-forms | DOR | ✅ 命中 |
| DOR Tax Forms & Instructions | mass.gov/info-details/massachusetts-dor-tax-forms-and-instructions | DOR | ✅ 命中 |
| Estate Tax | mass.gov/guides/estate-tax | DOR | ✅ 命中（含门槛说明，数值以页面为准） |
| DOR Estate Tax Forms | mass.gov/info-details/dor-estate-tax-forms-and-instructions | DOR | ✅ 命中（M-706 版本） |
| Mass. General Laws c.65C | mass.gov/lists/mass-general-laws-c65c | Trial Court | ✅ 命中 |
| Municipal Property Taxes Guide | mass.gov/guides/massachusetts-property-taxes | DOR | ✅ 命中正文 |
| Starting an LLC | mass.gov/info-details/starting-a-limited-liability-company-llc-in-massachusetts | DOR/Secretary | ✅ 命中（含 BOI 提示） |
| Starting a Corporation | mass.gov/info-details/starting-a-corporation-in-massachusetts | DOR/Secretary | ✅ 命中 |
| MA Law about Corporations | mass.gov/info-details/massachusetts-law-about-corporations | Trial Court | ✅ 命中 |
| MA Law about LLC/LLP | mass.gov/info-details/massachusetts-law-about-limited-liability-companies-and-limited-liability-partnerships | Trial Court | ✅ 命中 |
| Annual Certification of Entity Tax Status | mass.gov/info-details/massachusetts-annual-certification-of-entity-tax-status | DOR | ✅ 命中 |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| sec.state.ma.us/corporations | 域过滤无结果 | 改用 mass.gov 承载页为来源 |
| llcpronto.com / standardfilings.com / legalglass.org | 商业服务机构，非官方 | 仅作线索，不作关键结论来源 |
| mass.gov/DOR (http) | 重定向 | 归一为 https://www.mass.gov/orgs/massachusetts-department-of-revenue |

## 跨州污染检查

- 麻州包内 `ny.gov` / businessexpress 域名：0 处。
- 出现的 NYC / LLCTA / MCTMT 等词均在“禁止/无/隔离”语境。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成麻州州法。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-MA-B1-2-20261217-418c7439 | B1-2 | https://www.mass.gov/info-details/tax-rates | 200 | 2026-12-17T03:35:45+00:00 | `ac1cdeb1f7ea9a3d…` | Rates / Mass.gov An official website of the Commonwealth of Massachusetts Here's how you know Official websites use .mass.gov A .mass.gov website belongs to an  |
| EV-MA-A7-20261217-404232f5 | A7 | https://www.mass.gov/guides/sales-and-use-tax | 200 | 2026-12-17T03:35:35+00:00 | `fec338336b389478…` | guides, which provide more specific information detailing the sales tax compliance requirements for certain industries and types of contractors. |
| EV-MA-A6-20261217-d458a578 | A6 | https://www.mass.gov/guides/sales-and-use-tax | 200 | 2026-12-17T03:35:31+00:00 | `fec338336b389478…` | Department of Revenue search in Executive Office for Administration and Finance Search Taxes Sales and Use Tax for Businesses Sales and Use Tax … This page is l |
| EV-MA-A2-20261217-e6bde0ee | A2 | https://www.mass.gov/info-details/tax-rates | 200 | 2026-12-17T03:35:06+00:00 | `ac1cdeb1f7ea9a3d…` | Rates / Mass.gov An official website of the Commonwealth of Massachusetts Here's how you know Official websites use .mass.gov A .mass.gov website belongs to an  |
| EV-MA-A9-20261217-4e99d9ee | A9 | https://www.mass.gov/lists/mass-general-laws-c65c | 200 | 2026-12-17T03:35:40+00:00 | `22e74064e5a8870e…` | General Laws c.65C / Mass.gov An official website of the Commonwealth of Massachusetts Here's how you know Official websites use .mass.gov A .mass.gov website b |
| EV-MA-A5-20261217-2def2ae0 | A5 | https://www.mass.gov/guides/massachusetts-property-taxes | 200 | 2026-12-17T03:35:27+00:00 | `85037c6895325c8d…` | Massachusetts Municipal Property Taxes / Mass.gov An official website of the Commonwealth of Massachusetts Here's how you know Official websites use .mass.gov A |
| EV-MA-A4-20261217-56c78e9e | A4 | https://www.mass.gov/info-details/massachusetts-annual-certification-of-entity-tax-status | 200 | 2026-12-17T03:35:20+00:00 | `0ae7e5f0e2e260ac…` | Certification of Entity Tax Status / Mass.gov An official website of the Commonwealth of Massachusetts Here's how you know Official websites use .mass.gov A .ma |
| EV-MA-A3-20261217-ed69f468 | A3 | https://www.mass.gov/service-details/massachusetts-tax-rates | 200 | 2026-12-17T03:35:13+00:00 | `ac1cdeb1f7ea9a3d…` | Massachusetts Here's how you know Official websites use .mass.gov A .mass.gov website belongs to an official government organization in Massachusetts. |
| EV-MA-A1-20261217-d1eea56c | A1 | https://www.mass.gov/service-details/massachusetts-tax-rates | 200 | 2026-12-17T03:35:00+00:00 | `ac1cdeb1f7ea9a3d…` | Massachusetts Here's how you know Official websites use .mass.gov A .mass.gov website belongs to an official government organization in Massachusetts. |
