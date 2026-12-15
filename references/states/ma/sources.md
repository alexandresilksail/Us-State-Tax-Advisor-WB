---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# MA Sources — 马萨诸塞州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Massachusetts Department of Revenue（DOR） | mass.gov | 个税、corporate excise、sales/use、withholding、estate、deeds excise、local services | ✅ WebSearch 命中多个权威深链 |
| Secretary of the Commonwealth / Corporations Division | mass.gov | 实体设立、annual report、UCC、entity search | ✅ 命中多个权威页 |
| Department of Unemployment Assistance（DUA） | mass.gov | 失业保险 | ✅ 由 employer obligations 页确认 |
| Department of Industrial Accidents（DIA） | mass.gov | 工伤补偿 | ✅ 由 employer obligations 页确认 |
| Department of Family and Medical Leave（PFML） | mass.gov | Paid Family & Medical Leave | ✅ 由 DOR tax forms 页确认 |
| Trial Court Law Libraries | mass.gov | 州法（c.65C 等）文本 | ✅ 命中 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| MA DOR Home | https://www.mass.gov/orgs/massachusetts-department-of-revenue | DOR | 税务总入口 |
| MA Tax Rates | https://www.mass.gov/service-details/massachusetts-tax-rates | DOR | 各税种州税率图（含 deeds/local option） |
| Business Taxes | https://www.mass.gov/guides/business-taxes | DOR | 企业税种、resale cert、withholding |
| Employer Tax Obligations | https://www.mass.gov/guides/employer-tax-obligations | DOR | 雇主义务（含 DUA/DIA/PFML 指引） |
| DOR Withholding Tax Forms | https://www.mass.gov/lists/dor-withholding-tax-forms | DOR | withholding 表格（M-3/M-4/M-941 等） |
| DOR Tax Forms & Instructions | https://www.mass.gov/info-details/massachusetts-dor-tax-forms-and-instructions | DOR | 全税种表格清单 |
| Estate Tax | https://www.mass.gov/guides/estate-tax | DOR | 州遗产税门槛与指南 |
| DOR Estate Tax Forms | https://www.mass.gov/info-details/dor-estate-tax-forms-and-instructions | DOR | M-706 等表格（按死亡日期） |
| Mass. General Laws c.65C | https://www.mass.gov/lists/mass-general-laws-c65c | Trial Court | 遗产税法条 |
| Municipal Property Taxes Guide | https://www.mass.gov/guides/massachusetts-property-taxes | DOR | 地方房产税、exemption、abatement |
| Starting an LLC | https://www.mass.gov/info-details/starting-a-limited-liability-company-llc-in-massachusetts | DOR/Secretary | LLC 设立、BOI 联邦提示 |
| Starting a Corporation | https://www.mass.gov/info-details/starting-a-corporation-in-massachusetts | DOR/Secretary | corp 设立、annual report |
| MA Law about Corporations | https://www.mass.gov/info-details/massachusetts-law-about-corporations | Trial Court | Corporations Division、entity search |
| MA Law about LLC/LLP | https://www.mass.gov/info-details/massachusetts-law-about-limited-liability-companies-and-limited-liability-partnerships | Trial Court | LLC/LLP 法规与机关 |
| Annual Certification of Entity Tax Status | https://www.mass.gov/info-details/massachusetts-annual-certification-of-entity-tax-status | DOR | 实体类型与定义 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证。
- 麻州有州个税 + 高收入附加税 surtax + 州遗产税 + deeds excise——多项并存，回答须分层。
- surtax 门槛与遗产税门槛随税年/死亡日期变化，禁止记忆。
- DUA（失业）/DIA（工伤）/PFML（家庭假）三机关分立，不可混写。
- 本次 sec.state.ma.us 未直接命中深链，实体注册以 mass.gov 承载页为来源。
