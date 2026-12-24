---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# NJ Sources — 新泽西州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| New Jersey Division of Taxation | nj.gov/treasury/taxation, nj.gov/taxation | GIT、CBT、sales/use、withholding、inheritance、RTF、excise | ✅ WebSearch 命中多个权威深链 |
| Division of Revenue and Enterprise Services（DORES） | nj.gov/treasury/revenue, nj.gov/njbgs | 实体设立、annual report、UCC、business records | ✅ 命中完整服务清单 |
| NJ Department of Labor and Workforce Development | nj.gov/labor | 失业/残障保险、wage | ✅ 由 payroll 页确认 |
| NJ Department of Treasury（Unclaimed Property） | nj.gov/treasury | 无人认领财产 | ⚠️ 未单独深链 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| Division of Taxation FAQs | https://www.nj.gov/treasury/taxation/njfaqs.shtml | Taxation | 全税种 FAQ 索引（GIT/Convenience/sales/inheritance/RTF） |
| NJ Taxation Home | https://www.nj.gov/taxation/ | Taxation | 最新 news / tax types |
| Employer Payroll Tax | https://www.nj.gov/treasury/taxation/businesses/payroll/index.shtml | Taxation | 雇主预扣总入口 |
| Payroll Tax Filing Information | https://www.nj.gov/treasury/taxation/businesses/payroll/payroll-filinginfo.shtml | Taxation | Convenience 规则、PA/NJ reciprocal、NJ-W3/W4 |
| Property Tax Relief | https://www.nj.gov/taxation/ptr/ptr/br1.shtml | Taxation | ANCHOR / Stay NJ / Senior Freeze |
| Inheritance Tax Rates | https://www.nj.gov/treasury/taxation/inheritance-estate/tax-rates.shtml | Taxation | inheritance class 税率与 estate 取消说明 |
| Inheritance and Estate Tax | https://www.nj.gov/treasury/taxation/inheritance-estate/inheritance.shtml | Taxation | resident/nonresident、waiver |
| Realty Transfer Fees FAQ | https://www.nj.gov/treasury/taxation/lpt/rtffaqs.shtml | Taxation | RTF、Affidavit、exemption |
| DORES Form/Register a Business | https://www.nj.gov/njbgs/swdev.shtml | DORES | 实体设立、年报、registered agent、证书 |
| DORES Copies of Entity Documents | https://www.nj.gov/treasury/revenue/copiesentities.shtml | DORES | 实体文件/年报副本 |
| NJ Treasury Business Services | https://www.nj.gov/treasury/business.shtml | Treasury | 在线商业服务总览 |
| DORES Public Records Guide | https://www.nj.gov/treasury/revenue/guiderequest.shtml | DORES | status report / standing certificate / UCC |
| Public Records Filing PDF | https://www.nj.gov/treasury/revenue/pdf/NJ_Public_Records_Filing.pdf | DORES | 实体类型代码、registered agent 要求 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证。
- 新州有 GIT + Inheritance Tax；Estate Tax 2018 起取消——两者不可混淆。
- Convenience of the Employer 是新州官方规则（见 payroll filing info），不是纽约污染；引用时指向 NJ 官方。
- PA/NJ reciprocal 有适用条件，回答须现查并说明条件。
- 部分搜索结果 URL 含重复斜杠（//、///），已归一为干净路径。
