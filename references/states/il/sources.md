---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# IL Sources — 伊利诺伊州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Illinois Department of Revenue（IDOR） | tax.illinois.gov | 个税、企业所得税、销售使用税、预扣、遗产税、转让税、特别税 | ✅ WebSearch 命中多个权威深链 |
| Illinois Secretary of State / Business Services | ilsos.gov | 实体设立、annual report、UCC、名称、good standing | ✅ 命中完整服务清单 |
| Illinois Department of Employment Security（IDES） | ides.illinois.gov | 失业保险、UI 利率、wage report | ✅ 命中多份官方 PDF |
| Illinois State Treasurer | illinoistreasurer.gov | 无人认领财产 | ⚠️ 域名确认，未单独深链 |
| Illinois DCEO | illinois.gov | 商业激励（EDGE 等） | ⚠️ 由 SOS 资源页指引 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| IL DOR Home | https://tax.illinois.gov/ | IDOR | 税务总入口（含最新公告/bulletin） |
| MyTax Illinois Facts | https://tax.illinois.gov/programs/mytax.html | IDOR | 申报、注册表、e-Services（REG-1/ST-1/IL-1040） |
| IL-1040 Instructions / Tax Assistance | https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/for-tax-assistance.html | IDOR | 个税申报协助与办公地点 |
| Real Estate Transfer Tax | https://tax.illinois.gov/research/taxinformation/property/rett.html | IDOR | RETT 规则、PTAX-203、ground lease |
| RETT Stamp Purchase (Counties) | https://tax.illinois.gov/research/taxinformation/property/realestate | IDOR | 县印花税、地方转让税、表格 |
| Property Taxes | https://tax.illinois.gov/research/taxinformation/property.html | IDOR | 房产税与转让税入口 |
| IL Property Tax System Guide (PDF) | https://tax.illinois.gov/content/dam/soi/en/web/tax/research/publications/documents/localgovernment/ptax-1004.pdf | IDOR | 地方房产税周期说明 |
| Property Tax Study — RETT history (PDF) | https://tax.illinois.gov/content/dam/soi/en/web/tax/research/publications/documents/localgovernment/ptax-1500.pdf | IDOR | 转让税历史与 home rule |
| SOS Business Services | https://ilsos.gov/departments/business_services/home.html | SOS | 实体/UCC/年报服务清单 |
| Incorporate / Organize LLC | https://ilsos.gov/business-services/incorporation.html | SOS | 设立 corp / NFP / LLC |
| Annual Report Filings | https://ilsos.gov/business-services/annual-reports.html | SOS | corp / NFP / LLC 年报 |
| Corp Annual Report Instructions | https://ilsos.gov/departments/business_services/annual_reports/corp_instructions.html | SOS | 年报资格/费用/agency 变更 |
| Corp Search / Good Standing | https://ilsos.gov/departments/business_services/corp.html | SOS | 实体检索、名称预留、证书 |
| IDES UI-3/40 (PDF) | https://ides.illinois.gov/content/dam/soi/en/web/ides/ides_forms_and_publications/UI-340.pdf | IDES | 雇主季度工资/缴费报告 |
| IDES UI rates EA (PDF) | https://ides.illinois.gov/content/dam/soi/en/web/ides/ides_forms_and_publications/EA-50_2026.pdf | IDES | 新雇主利率、experience factor |
| IDES worker UI guide (PDF) | https://ides.illinois.gov/content/dam/soi/en/web/ides/ides_forms_and_publications/CLI111L.pdf | IDES | 失业保险资格说明 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证。
- 伊州有州个税与州遗产税——与 TX/FL/WA 的“无州个税/无遗产税”相反，回答须分层。
- 芝加哥/库克县 home-rule 地方税按地点现查，禁止把地方税率当州税率。
- 部分搜索结果 URL 带 `?ref=` 等参数，已保留干净路径。
