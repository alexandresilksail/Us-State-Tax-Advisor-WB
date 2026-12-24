---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# TX Inventory Log — 德州实际访问记录

> 只记录本次实际检索/打开的官方页面。失败页与不可用 URL 严禁作来源（供 red-team pass 与机检参考）。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| Texas Comptroller | comptroller.texas.gov/taxes/ | CPA | ✅ 税种总清单，命中正文 |
| Franchise Tax | comptroller.texas.gov/taxes/franchise/ | CPA | ✅ 命中 |
| Sales & Use Tax | comptroller.texas.gov/taxes/sales/ | CPA | ✅ 命中 |
| Sales Tax Permit | comptroller.texas.gov/taxes/sales/sales-tax-permit/ | CPA | ✅ 命中 |
| Sales Tax Rate Locator | comptroller.texas.gov/salestaxrate/ | CPA | ✅ 命中 |
| Texas Taxes Help | comptroller.texas.gov/web-forms/tax-help | CPA | ✅ 命中 |
| Business in Texas | sos.texas.gov/business | SOS | ✅ 命中完整服务清单 |
| SOS Filing Options | sos.texas.gov/corp/options.shtml | SOS | ✅ 命中 |
| New Texas Employer Information | twc.texas.gov/businesses/new-texas-employer-information | TWC | ✅ 命中 |
| Responsibilities of a Liable Employer | twc.texas.gov/payroll-records-requirements | TWC | ✅ 命中 |
| TWC Unemployment Tax Program | twc.texas.gov/businesses/unemployment-tax | TWC | ✅ 命中 |
| Unemployment Tax Services | twc.texas.gov/businesses/unemployment-tax-services | TWC | ✅ 命中 |

## 失败 / 不可用 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| sos.texas.gov/corp/instructions/908.shtml | 提到 federal Corporate Transparency Act（联邦 BOI 背景） | 仅作联邦层背景，不作德州州法来源 |
| http://sos.texas.gov/（首页） | 首页导航壳 | 用 `/business` 深链替代 |
| 搜索结果中带 `?trk=`/`?utm_` 跟踪参数的 URL | 非规范化参数 | 保留干净路径 |

## 跨州污染检查

- 德州包内 `ny.gov` / businessexpress 域名：0 处。
- 出现的 NYC / LLCTA / Yonkers 等词均在"禁止/无"语境（说明德州无此规则），非套用纽约规则。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成德州州法。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-TX-B1-2-20261217-e9df7b6d | B1-2 | https://comptroller.texas.gov/taxes/franchise/ | 200 | 2026-12-17T03:32:00+00:00 | `70eea2fab488c822…` | Franchise Tax Skip navigation Don Huffines Texas Comptroller of Public Accounts Don Huffines Texas Comptroller of Public Accounts Menu Don Huffines Texas Comptr |
| EV-TX-A9-20261217-3e0586a7 | A9 | https://comptroller.texas.gov/taxes/ | 200 | 2026-12-17T03:31:54+00:00 | `e9561a62e946add6…` | Franchise Tax Search Account Status Terminate or Reinstate a Business Motor Vehicle Taxes and Surcharges Property Tax Assistance All Taxes and Fees Tax Informat |
| EV-TX-A4-20261217-9e3f8067 | A4 | https://comptroller.texas.gov/taxes/franchise/ | 200 | 2026-12-17T03:31:42+00:00 | `70eea2fab488c822…` | Franchise Tax Skip navigation Don Huffines Texas Comptroller of Public Accounts Don Huffines Texas Comptroller of Public Accounts Menu Don Huffines Texas Comptr |
| EV-TX-A3-20261217-0b38ea84 | A3 | https://comptroller.texas.gov/taxes/franchise/ | 200 | 2026-12-17T03:31:37+00:00 | `70eea2fab488c822…` | Franchise Tax Skip navigation Don Huffines Texas Comptroller of Public Accounts Don Huffines Texas Comptroller of Public Accounts Menu Don Huffines Texas Comptr |
| EV-TX-A1-20261217-190d9544 | A1 | https://comptroller.texas.gov/taxes/ | 200 | 2026-12-17T00:32:41+00:00 | `e9561a62e946add6…` | Texas Taxes Skip navigation Don Huffines Texas Comptroller of Public Accounts Don Huffines Texas Comptroller of Public Accounts Menu Don Huffines Texas Comptrol |
| EV-TX-A5-20261217-bd668b57 | A5 | https://comptroller.texas.gov/taxes/sales/ | 200 | 2026-12-17T03:31:46+00:00 | `0ee1ed978ac4b01e…` | Permit Application Franchise Tax Search Account Status Terminate or Reinstate a Business Motor Vehicle Taxes and Surcharges Property Tax Assistance All Taxes an |
