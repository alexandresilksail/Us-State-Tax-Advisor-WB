---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# IL Inventory Log — 伊利诺伊州实际访问记录

> 只记录本次实际检索/命中的官方页面。失败页与未验证的推测 URL 严禁作来源。访问日期：2026-12-11。

## 成功命中（WebSearch 返回权威内容）

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| MyTax Illinois Facts | tax.illinois.gov/programs/mytax.html | IDOR | ✅ 命中（REG-1/ST-1/IL-1040/e-Services） |
| IL-1040 Instructions / Tax Assistance | tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/for-tax-assistance.html | IDOR | ✅ 命中正文 |
| IL DOR Home | tax.illinois.gov/ | IDOR | ✅ 命中（tax types、latest bulletins） |
| Real Estate Transfer Tax | tax.illinois.gov/research/taxinformation/property/rett.html | IDOR | ✅ 命中（PTAX-203、ground lease） |
| Property Taxes | tax.illinois.gov/research/taxinformation/property.html | IDOR | ✅ 命中 |
| RETT Stamp Purchase (Counties) | tax.illinois.gov/research/taxinformation/property/realestate | IDOR | ✅ 命中（县税/home rule） |
| Property Tax System Guide (PDF) | .../ptax-1004.pdf | IDOR | ✅ 命中正文 |
| Property Tax Study RETT (PDF) | .../ptax-1500.pdf | IDOR | ✅ 命中正文 |
| SOS Business Services | ilsos.gov/departments/business_services/home.html | SOS | ✅ 命中完整服务清单 |
| Corp Annual Report Instructions | ilsos.gov/departments/business_services/annual_reports/corp_instructions.html | SOS | ✅ 命中 |
| File an Annual Report | ilsos.gov/business-services/annual-reports.html | SOS | ✅ 命中 |
| Incorporate / Terminate LLC | ilsos.gov/business-services/incorporation.html | SOS | ✅ 命中 |
| Corp Search / Good Standing | ilsos.gov/departments/business_services/corp.html | SOS | ✅ 命中 |
| IDES UI-3/40 (PDF) | ides.illinois.gov/.../UI-340.pdf | IDES | ✅ 命中正文 |
| IDES UI rates EA (PDF) | ides.illinois.gov/.../EA-50_2026.pdf | IDES | ✅ 命中正文 |
| IDES worker UI guide (PDF) | ides.illinois.gov/.../CLI111L.pdf | IDES | ✅ 命中正文 |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| tax.illinois.gov?ref=smartseniordaily.com/ | 带第三方追踪参数 | 保留干净路径 tax.illinois.gov/ |
| tax.illinois.gov/?ref=ambrook | 同上 | 保留干净路径 |
| tax.illinois.gov/#&panel1-1 | 锚点 URL | 归并为首页 |
| illinoistreasurer.gov/... UCP | 本次未单独验证深链 | UCP 主题标导航级，不编造细节 |
| illinois.gov DCEO EDGE | 未单独深链 | 由 SOS 资源页指引，标导航级 |

## 跨州污染检查

- 伊州包内 `ny.gov` / businessexpress 域名：0 处。
- 出现的 NYC / LLCTA / MCTMT 等词均在“禁止/无/隔离”语境，非套用纽约规则。
- 联邦 BOI（fincen.gov）标注为联邦层，未写成伊州州法。

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-IL-A7-20261217-25eddce2 | A7 | https://ilsos.gov/departments/business_services/home.html | 200 | 2026-12-17T03:34:36+00:00 | `4c864e786fe3b8a3…` | Departments Business Services Business Services Springfield Office 501 S. |
