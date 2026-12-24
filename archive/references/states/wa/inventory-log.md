---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# WA Inventory Log — 华州实际访问记录

> 只记录本次实际检索/命中的官方页面。失败页与未验证的推测 URL 严禁作来源。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| Businesses 总入口 | dor.wa.gov/node/826 | DOR | ✅ 命中（营业执照/税率/VDA/UCP/激励） |
| 商业税及职业税（中文） | dor.wa.gov/zh-hans/yuyanfuwu/shangyeshuijizhiyeshui | DOR | ✅ 命中（B&O 全框架） |
| B&O 税率上调公告（中文） | dor.wa.gov/zh-hans/node/183081 | DOR | ✅ 命中 |
| Business Tax Basics PDF | dor.wa.gov/sites/default/files/2022-03/BusinessTaxBasics_0.pdf | DOR | ✅ 命中（三大州税总框架） |
| Business tax structure（行业指南） | dor.wa.gov/education/industry-guides/mortgage-brokers/business-tax-structure-washington-state | DOR | ✅ 命中（无公司/个人 income tax、local B&O 说明） |
| Real Estate Excise Tax | dor.wa.gov/REET | DOR | ✅ 命中（REET 门槛与规则） |
| Unclaimed Property | dor.wa.gov/node/137 | DOR | ✅ 命中（UCP 由 DOR 保管） |
| 语言服务 | dor.wa.gov/node/716 | DOR | ✅ 命中（营业执照/房产税减免/UCP 入口） |
| WA Unemployment Taxes | esd.wa.gov/employer-requirements/unemployment-taxes | ESD | ✅ 命中 |
| How Tax Rates Are Determined | esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates | ESD | ✅ 命中（experience/social/EAF） |
| Corporations & Charities | sos.wa.gov/corps/ | SOS | ✅ 命中完整服务清单 |
| Business Entities Filings | sos.wa.gov/zh-hant/node/11802 | SOS | ✅ 命中 |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| dor.wa.gov/taxes-rates/business-occupation-tax | 推测路径，未验证 | 已替换为 B&O 中文页 |
| dor.wa.gov/taxes-rates/sales-use-tax | 推测路径，未验证 | 已替换为 Business Tax Basics PDF |
| dor.wa.gov/taxes-rates/selective-excise-taxes | 推测路径，未验证 | 已替换为 node/826 |
| dor.wa.gov/taxes-rates/tax-rates | 推测路径，未验证 | 已替换为 node/826 |
| dor.wa.gov/get-form-publication/publications/estate-tax | 推测路径，未验证 | 已替换为 node/826（遗产税详页现场导航） |
| dor.wa.gov/get-form-publication/publications/property-tax | 推测路径，未验证 | 已替换为 node/826 |
| dor.wa.gov/get-form-publication/business-licenses | 推测路径，未验证 | 已替换为 node/826 |
| www.treasury.wa.gov/Unclaimed-Property | 机关错误：华州 UCP 归 DOR 非 Treasurer | 已替换为 dor.wa.gov/node/137 |
| 搜索结果中 mailto:bls@dor.wa.gov/... 等 | URL 被污染成邮箱前缀 | 严禁作来源，取干净路径 |

## 跨州污染检查

- 华州包内 `ny.gov` / businessexpress 域名：0 处。
- 出现的 NYC / LLCTA / Yonkers 等词均在"禁止/无"语境（说明华州无此规则），非套用纽约规则。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成华州州法。
- estate tax（州遗产税）为华州真实州税，与 TX/FL/CA 不同，已在本州正确标注。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-WA-C1-20261217-f7e59713 | C1 | https://dor.wa.gov/taxes-rates/income-tax/frequently-asked-questions-about-income-tax | 200 | 2026-12-17T03:34:11+00:00 | `2af2ce6578098f6c…` | Frequently asked questions about income tax / Washington Department of Revenue Skip to main content English Español 简体中文 한국어 Русский Tiếng Việt Language Help Wa |
| EV-WA-A10-20261217-9062d039 | A10 | https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates | 200 | 2026-12-17T03:34:05+00:00 | `a56b261048442201…` | requirements Reports and taxes Quarterly reports Unemployment taxes What to expect during an audit Closing your business tax account Managing current and former |
| EV-WA-A8-20261217-97d87a05 | A8 | https://dor.wa.gov/REET | 200 | 2026-12-17T03:33:59+00:00 | `1b20901127ed85ed…` | Controlling Interest Transfer Returns can now be submitted electronically on My DOR !* If you need assistance reporting a controlling interest transfer, please  |
| EV-WA-A7-20261217-9928c7c9 | A7 | https://dor.wa.gov/REET | 200 | 2026-12-17T03:33:49+00:00 | `1b20901127ed85ed…` | capital, profits, or beneficial interest in the voting stock of the corporation. |
| EV-WA-A3-20261217-a185da18 | A3 | https://dor.wa.gov/taxes-rates/income-tax/frequently-asked-questions-about-income-tax | 200 | 2026-12-17T03:33:42+00:00 | `2af2ce6578098f6c…` | Frequently asked questions about income tax / Washington Department of Revenue Skip to main content English Español 简体中文 한국어 Русский Tiếng Việt Language Help Wa |
