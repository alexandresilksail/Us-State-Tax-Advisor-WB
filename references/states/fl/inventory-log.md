---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# FL Inventory Log — 佛州实际访问记录

> 只记录本次实际检索/命中的官方页面。失败页与未验证的推测 URL 严禁作来源。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| General Tax Administration | floridarevenue.com/taxes/pages/default.aspx | DOR | ✅ 命中正文 |
| New Business Start-Up Kit | floridarevenue.com/taxes/businesses/Pages/newbusiness_startup.aspx | DOR | ✅ 命中（含各税种概览） |
| Florida Sales and Use Tax | floridarevenue.com/taxes/taxesfees/Pages/sales_tax.aspx | DOR | ✅ 命中（remote sales / marketplace 规则） |
| Discretionary Sales Surtax | floridarevenue.com/taxes/taxesfees/pages/discretionary.aspx | DOR | ✅ 命中（县级附加税规则） |
| eFile & Pay SUT | floridarevenue.com/taxes/eservices/Pages/sutlogin.aspx | DOR | ✅ 命中（2025-12 新系统） |
| Florida Reemployment Tax | floridarevenue.com/taxes/rt | DOR | ✅ 命中（新雇主利率、liable 判定） |
| Reemployment Additional Topics | floridarevenue.com/taxes/taxesfees/Pages/rt_addtl_topics.aspx | DOR | ✅ 命中 |
| eFile Reemployment Tax | floridarevenue.com/taxes/eservices/pages/rtlogin.aspx | DOR | ✅ 命中（2027 税率、E-Verify） |
| Division of Corporations (Sunbiz) | dos.myflorida.com/sunbiz | DOS | ✅ 命中完整服务清单 |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| floridarevenue.com/taxes/taxesfees/Pages/cit.aspx | 推测路径，未经打开验证 | 已替换为 newbusiness_startup.aspx |
| floridarevenue.com/taxes/taxesfees/Pages/doc_stamp.aspx | 推测路径，未验证 | 已替换为 newbusiness_startup.aspx |
| floridarevenue.com/taxes/taxesfees/Pages/surtax.aspx | 推测路径，实际为 discretionary.aspx | 已替换 |
| floridarevenue.com/taxes/taxesfees/Pages/voluntary-disclosures.aspx | 推测路径，未验证 | 已替换为 taxes 总入口 |
| floridarevenue.com/property/default.aspx | 推测路径，未验证 | 已替换为 taxes 总入口 |
| floridahealth.gov/.../office-of-medical-marijuana-policy | 本次未验证 | 大麻主题标导航级，不编造细节 |
| floridarevenue.com/taxes/taxesfees/Pages/sales_tax.aspx?force_isolation=true | 带隔离测试参数 | 保留干净路径 |

## 跨州污染检查

- 佛州包内 `ny.gov` / businessexpress 域名：0 处。
- 出现的 NYC / LLCTA / Yonkers 等词均在"禁止/无"语境（说明佛州无此规则），非套用纽约规则。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成佛州州法。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-FL-C4-20261217-405a5141 | C4 | https://floridarevenue.com/taxes/eservices/pages/rtlogin.aspx | 200 | 2026-12-17T03:33:37+00:00 | `d868f0f0ce1b56ca…` | eServices . |
| EV-FL-C3-20261217-0381ef5c | C3 | https://floridarevenue.com/taxes/eservices/Pages/sutlogin.aspx | 200 | 2026-12-17T03:33:30+00:00 | `17c4f18e9caa2753…` | eServices account and to receive a user ID and password. |
| EV-FL-B1-2-20261217-f26ff816 | B1-2 | https://floridarevenue.com/taxes/pages/default.aspx | 200 | 2026-12-17T03:33:24+00:00 | `e2558edd378af4cb…` | Taxes, Fees, and Remittances Enroll to eFile and Pay More eServices... |
| EV-FL-B1-1-20261217-a575f9a1 | B1-1 | https://floridarevenue.com/taxes/taxesfees/pages/discretionary.aspx | 200 | 2026-12-17T03:33:13+00:00 | `a8641a4c94a2564e…` | Discretionary Sales Surtax Turn on more accessible mode Turn off more accessible mode Skip to Main Content Home Child Support Property Tax General Tax Tax Data  |
| EV-FL-A8-20261217-366574ec | A8 | https://floridarevenue.com/taxes/taxesfees/pages/discretionary.aspx | 200 | 2026-12-17T03:33:03+00:00 | `a8641a4c94a2564e…` | Discretionary Sales Surtax Turn on more accessible mode Turn off more accessible mode Skip to Main Content Home Child Support Property Tax General Tax Tax Data  |
| EV-FL-A7-20261217-50ad7c8b | A7 | https://floridarevenue.com/taxes/eservices/Pages/sutlogin.aspx | 200 | 2026-12-17T03:32:54+00:00 | `17c4f18e9caa2753…` | eServices account and to receive a user ID and password. |
| EV-FL-A5-20261217-e496c936 | A5 | https://floridarevenue.com/taxes/rt | 200 | 2026-12-17T03:32:46+00:00 | `d1c91f063f15ba55…` | Reemployment Tax Turn on more accessible mode Turn off more accessible mode Skip to Main Content Home Child Support Property Tax General Tax Tax Data Contact Ad |
| EV-FL-A4-20261217-3082e9ff | A4 | https://floridarevenue.com/taxes/taxesfees/Pages/sales_tax.aspx | 200 | 2026-12-17T03:32:30+00:00 | `5978949699567f72…` | Discretionary Sales Surtax Many Florida counties have a discretionary sales surtax (county tax) that applies to most transactions subject to the sales or use ta |
| EV-FL-A3-20261217-484a96ae | A3 | https://floridarevenue.com/taxes/businesses/Pages/newbusiness_startup.aspx | 200 | 2026-12-17T03:32:20+00:00 | `e09e7b5c2cf10198…` | Businesses Tax Information Publications Tax Law Library External Resources Small Business Development Center Page Content New Business Start-Up Kit New Business |
| EV-FL-A1-20261217-c19c34b6 | A1 | https://floridarevenue.com/taxes/pages/default.aspx | 200 | 2026-12-17T03:32:11+00:00 | `e2558edd378af4cb…` | Taxes, Fees, and Remittances Enroll to eFile and Pay More eServices... |
