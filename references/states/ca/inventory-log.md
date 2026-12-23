---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# CA Inventory Log — 实际打开的官方页面证据

> 只记录本次实际打开/命中的页面；失败页一并记录，**严禁作来源**。2026-12-11。

## 成功打开（可作来源候选）

| # | URL | 机关 | 方式 | 观察 |
|---|---|---|---|---|
| 1 | sos.ca.gov/business-programs/business-entities | SOS | WebFetch | 实体设立、名称预留、status 证书、Statement of Information；无 LLCTA 类州级披露入口 |
| 2 | ftb.ca.gov/businesses/index.shtml | FTB | WebFetch（更新 2025-09-27） | Business filing、appportionment、business tax rates、credits（California Competes / research / PTE elective tax） |
| 3 | dir.ca.gov | DIR | WebFetch | Employers：license/permit、workers' comp、public works、wage、Cal/OSHA、apprenticeship |
| 4 | abc.ca.gov | ABC | WebFetch | Licensing、Enforcement、Education；酒牌与 cannabis/hemp 分列 |
| 5 | oag.ca.gov/charities | AG | WebFetch | Charities Registry：initial/renewal/delinquency/dissolution；CT-1/RRF-1/CT-TR-1；2026-08-25 启用新在线申报 |
| 6 | cdtfa.ca.gov/taxes-and-fees/sutprograms.htm | CDTFA | WebSearch 命中 | 销售/使用税三组件、seller's permit、申报、VDA、找税率 |
| 7 | cdtfa.ca.gov/taxes-and-fees/faqseller.htm | CDTFA | WebSearch 命中 | 谁须登记 seller's permit、engaged in business 判定 |
| 8 | cdtfa.ca.gov/industry/retailers-and-purchasers-of-digital-products/ | CDTFA | WebSearch 命中 | 数字产品应税性（SB 122，2027-01-01 起） |
| 9 | cdtfa.ca.gov/formspubs/pub123-c.pdf | CDTFA | WebSearch 命中 | 合格购买者、使用税登记与申报（Pub 123-C 中文） |
| 10 | edd.ca.gov/pdf_pub_ctr/DE44.pdf | EDD | WebSearch 命中 | 雇主指南：UI/ETT/SDI/PIT、ABC Test、登记（DE 44） |
| 11 | edd.ca.gov/siteassets/files/pdf_pub_ctr/de202.pdf | EDD | WebSearch 命中 | 税率与截止日表（DE 202） |
| 12 | edd.ca.gov/en/payroll_taxes/Determine_Taxable_Wages | EDD | WebSearch 命中 | UI/ETT/SDI 应税工资计算 |

## 打开失败（严禁作来源）

| URL | 机关 | 结果 | 处理 |
|---|---|---|---|
| ftb.ca.gov/businesses/index.html | FTB | 404 | 改用 index.shtml（已成功） |
| edd.ca.gov/en/payroll_taxes/ | EDD | CloudFront 403 | 改用 WebSearch 命中官方 PDF（已成功覆盖） |
| edd.ca.gov/en/payroll_taxes/employer_payroll_taxes/ | EDD | 404 | 改用 PDF 指南 |
| dcc.ca.gov | DCC | 工具层本地回退被禁用 | 大麻许可主题标"导航级 / 待核实"，不建专题级 |
| cdtfa.ca.gov/taxes-and-fees/sales-use-tax.htm | CDTFA | 404（猜测路径） | 改用 sutprograms.htm（已成功） |
| cdtfa.ca.gov（首页） | CDTFA | 仅导航壳，静态渲染差 | 用具体深链替代首页 |
| sos.ca.gov/business-programs（猜测） | SOS | 404 | 改用已验证的 business-entities 页；entity-registration.md 内联邦 BOI 链接改用 fincen.gov |

## 试点成本小结

- 首轮试点 11 次尝试：成功 6、失败 5（失败率约 45%）。
- 二轮针对性检索（WebSearch）成功命中 EDD / CDTFA 权威页，补上试点缺口。
- 结论：EDD/CDTFA 直接 WebFetch 有拦截，但经 WebSearch 命中官方 PDF/深链可覆盖核心主题；DCC 仍受限，大麻许可只能导航级。深链判据因此下调为 ≥2。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-CA-A11-20261217-895ff1ef | A11 | https://cdtfa.ca.gov/taxes-and-fees/sutprograms.htm | 200 | 2026-12-17T03:31:28+00:00 | `1e3fdba1be7c7671…` | Taxes & Fees Tax Resources Calculators Tax Education Forms & Publications Industry Guides Tax Guide for Local Jurisdictions and Districts Research & Data Tools  |
| EV-CA-A8-20261217-1f37068a | A8 | https://edd.ca.gov/en/payroll_taxes/Determine_Taxable_Wages | 200 | 2026-12-17T03:31:23+00:00 | `f4d360e7e6996f9c…` | Determine Taxable Wages and Calculate Taxes Skip to Main Content English language options Select Your Language English عربي (Arabic) հայերեն (Armenian) 简体中文 (Ch |
