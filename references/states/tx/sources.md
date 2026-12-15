---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# TX Sources — 德州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`（L1 法规 / L2 机关指引与表格 / L3 官方 FAQ / L4 权威二手，仅补充）。
> 只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Comptroller of Public Accounts（CPA） | comptroller.texas.gov | 销售使用税、franchise tax、房产税协助、特别税、unclaimed property | ✅ WebSearch 命中权威页 |
| Secretary of State（SOS） | sos.texas.gov | 实体设立（SOSPortal）、名称、UCC、商标、认证 | ✅ WebSearch 命中权威页 |
| Texas Workforce Commission（TWC） | twc.texas.gov | 失业税（UI）、新雇主、工资记录、季度申报 | ✅ WebSearch 命中权威页 |
| Texas Alcoholic Beverage Commission（TABC） | tabc.texas.gov | 酒牌与酒类许可 | ✅ 域名确认（入口见下） |
| Attorney General（AG） | texasattorneygeneral.gov | 新雇员报告、慈善登记 | 州级机关，未单独深链 |
| Texas Department of Insurance（TDI） | tdi.texas.gov | 工伤补偿保险 | 州级机关，未单独深链 |
| 县 Appraisal District | 各县官网 | 房产税评估、homestead、protest | 地方层，按县查 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| Texas Taxes | https://comptroller.texas.gov/taxes/ | CPA | 全部税种总入口（100+ 税/费），证明无 individual income tax 类目 |
| Franchise Tax | https://comptroller.texas.gov/taxes/franchise/ | CPA | franchise tax（margin）、no tax due、报告 |
| Sales & Use Tax | https://comptroller.texas.gov/taxes/sales/ | CPA | 销售税许可、nexus、使用税、地方组件 |
| Sales Tax Permit Application | https://comptroller.texas.gov/taxes/sales/sales-tax-permit/ | CPA | 销售税许可登记 |
| Sales Tax Rate Locator | https://comptroller.texas.gov/salestaxrate/ | CPA | 按地址查销售税率（数字现查，不写死） |
| Property Tax Assistance | https://comptroller.texas.gov/taxes/property-tax/ | CPA | 房产税协助（县级征收） |
| Unclaimed Property | https://comptroller.texas.gov/programs/unclaimed-property/ | CPA | 无人认领财产 |
| Business in Texas | https://sos.texas.gov/business | SOS | 实体设立、名称、管理、UCC、商标任务导航 |
| SOS Filing Options | https://sos.texas.gov/corp/options.shtml | SOS | 备案方式、加急、费用说明 |
| TWC Unemployment Tax Program | https://twc.texas.gov/businesses/unemployment-tax | TWC | UI 税总览、登记、申报、税率 |
| New Texas Employer Information | https://twc.texas.gov/businesses/new-texas-employer-information | TWC | 新雇主责任、雇员分类、应税工资、新雇员报告 |
| Responsibilities of a Liable Employer | https://twc.texas.gov/payroll-records-requirements | TWC | 登记、报告、记录保存（4 年）、状态变更 |
| FinCEN BOI（联邦） | https://www.fincen.gov/boi | FinCEN | 联邦受益所有权信息，联邦层，非德州州法 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证（见 `../../shared/verification-protocol.md`）。
- 德州无州个人所得税——这是本州回答的高频关键点，但仍须以官方来源确认，不从记忆断言具体条款。
- 部分搜索结果 URL 被污染（如带邮箱前缀），严禁作为来源；只用上表干净域名深链。
