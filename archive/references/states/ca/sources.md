---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# CA Sources — 加州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`（L1 法规 / L2 机关指引与表格 / L3 官方 FAQ / L4 权威二手，仅补充）。
> 只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际打开证据与失败页见 `inventory-log.md`。**失败页严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Secretary of State（SOS） | sos.ca.gov | 实体设立 / 名称 / 年报（Statement of Information）/ 认证 / UCC | ✅ 打开 |
| Franchise Tax Board（FTB） | ftb.ca.gov | 个人所得税、公司税、PTE elective tax、抵免 | ✅ 打开（index.shtml；.html 路径 404） |
| Dept. of Tax & Fee Administration（CDTFA） | cdtfa.ca.gov | 销售与使用税、seller's permit、地方/区税率、数字产品 | ✅ 本次经 WebSearch 命中权威页（见下） |
| Employment Development Dept.（EDD） | edd.ca.gov | UI / ETT / SDI / PFL / PIT 预扣、雇主指南 | ✅ 本次经 WebSearch 命中 DE44 / DE202 PDF（见下） |
| Dept. of Industrial Relations（DIR） | dir.ca.gov | 许可、工伤、public works、工资、Cal/OSHA、学徒 | ✅ 打开 |
| Alcoholic Beverage Control（ABC） | abc.ca.gov | 酒牌、cannabis/hemp 分列许可 | ✅ 打开 |
| Dept. of Cannabis Control（DCC） | dcc.ca.gov | 大麻许可与监管 | ⚠️ 试点工具层受限未打开 → 相关主题标导航级 |
| Attorney General（AG）Charities | oag.ca.gov | 慈善募捐登记（Registry of Charities and Fundraisers） | ✅ 打开 |

## 本次实际打开的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| Sales & Use Tax in California | https://cdtfa.ca.gov/taxes-and-fees/sutprograms.htm | CDTFA | 销售/使用税三组件（州/地方/district）、seller's permit、申报、VDA |
| Obtaining a Seller's Permit（FAQ） | https://cdtfa.ca.gov/taxes-and-fees/faqseller.htm | CDTFA | 谁须登记、engaged in business 判定、临时许可 |
| Tax Guide for Digital Products | https://cdtfa.ca.gov/industry/retailers-and-purchasers-of-digital-products/ | CDTFA | 数字产品应税性（2027-01-01 起 SB 122 扩展有形个人财产定义） |
| 加州企业使用税（Pub 123-C，中文） | https://cdtfa.ca.gov/formspubs/pub123-c.pdf | CDTFA | 合格购买者、使用税登记与申报路径 |
| California Employer's Guide（DE 44） | https://edd.ca.gov/pdf_pub_ctr/DE44.pdf | EDD | 雇主税总览、UI/ETT/SDI/PIT、ABC Test、登记 |
| 2026 Federal & State Payroll Taxes（DE 202） | https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de202.pdf | EDD | 税率表与申报截止日（数字须按税年现查，不写死） |
| Determine Taxable Wages | https://edd.ca.gov/en/payroll_taxes/Determine_Taxable_Wages | EDD | UI/ETT/SDI 应税工资计算 |
| Business Entities | https://sos.ca.gov/business-programs/business-entities | SOS | 实体设立、名称预留、status、Statement of Information |
| Charities Registry | https://oag.ca.gov/charities | AG | 慈善登记、renewal、delinquency、CT-1/RRF-1 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证（见 `../../shared/verification-protocol.md`）。
- CDTFA / EDD 站点对直接抓取有 CloudFront 拦截风险；若 WebFetch 403/404，改用 WebSearch 命中官方 PDF 或换路径，并在 `inventory-log.md` 记录失败。
