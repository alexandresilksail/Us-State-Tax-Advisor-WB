---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# WA Sources — 华盛顿州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Department of Revenue（DOR） | dor.wa.gov | B&O tax、销售使用税、房产税、REET、遗产税、UCP、商业执照 | ✅ WebSearch 命中多个权威深链 |
| Secretary of State / Corporations & Charities | sos.wa.gov | 实体设立（CCFS）、名称、年报、UCC、商标、慈善登记 | ✅ WebSearch 命中权威页 |
| Employment Security Department（ESD） | esd.wa.gov | UI 失业税、税率、季度报告 | ✅ WebSearch 命中权威页 |
| Paid Leave WA | paidleave.wa.gov | Paid Leave 项目 | ✅ 官方域名确认 |
| WSLCB | liquorandcannabis.wa.gov | 酒与大麻许可 | ✅ 官方域名确认 |
| Department of Labor & Industries（L&I） | lni.wa.gov | 工伤、建筑 | 州级机关，未单独深链 |
| 联邦（不重复建） | irs.gov / fincen.gov | 联邦个税 / BOI | 联邦白名单 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| Businesses 总入口 | https://dor.wa.gov/node/826 | DOR | 营业执照、销售税率、reseller permit、VDA、UCP、激励入口 |
| 商业税及职业税（B&O，中文） | https://dor.wa.gov/zh-hans/yuyanfuwu/shangyeshuijizhiyeshui | DOR | B&O 总收入税、50+ 分类、小企业抵免、MATC |
| Business Tax Basics（PDF） | https://dor.wa.gov/sites/default/files/2022-03/BusinessTaxBasics_0.pdf | DOR | B&O / 销售税 / 使用税 / 房产税 / UCP / 审计申诉总框架 |
| Real Estate Excise Tax（REET） | https://dor.wa.gov/REET | DOR | 房地产转让税、门槛、controlling interest transfer |
| Unclaimed Property（UCP） | https://dor.wa.gov/node/137 | DOR | 无主财产保管、holder 报告、申领 |
| WA Unemployment Taxes | https://esd.wa.gov/employer-requirements/unemployment-taxes | ESD | UI 概览、如何申报、争议 |
| How Tax Rates Are Determined | https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates | ESD | experience/social/EAF 构成、新雇主利率 |
| Corporations & Charities | https://sos.wa.gov/corps/ | SOS | 实体备案、年报、注册代理、慈善、CCFS |
| FinCEN BOI（联邦） | https://www.fincen.gov/boi | FinCEN | 联邦受益所有权信息，联邦层，非华州州法 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证（见 `../../shared/verification-protocol.md`）。
- 华州无州个人所得税，但有 B&O 总收入税与 capital gains tax，且征 state estate tax；回答须逐项区分。
- 本次若干推测的 DOR 英文路径（taxes-rates/*、get-form-publication/*）未获验证，已替换为上表已命中深链；具体税种的详页 Prompts 应现场用 DOR 站内导航抵达，不从记忆给 URL。
- 部分搜索结果 URL 被污染（mailto: 前缀），严禁作为来源。
