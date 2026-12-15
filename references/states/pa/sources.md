---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# PA Sources — 宾夕法尼亚州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Pennsylvania Department of Revenue | pa.gov/agencies/revenue | PIT、CNIT、sales/use、withholding、inheritance、realty transfer、excise | ✅ WebSearch 命中多个权威深链 |
| Department of State / Bureau of Corporations and Charitable Organizations（BCCO） | pa.gov/agencies/dos | 实体设立、annual report、UCC、fictitious name、慈善 | ✅ 命中完整服务清单 |
| Department of Labor and Industry（L&I） | pa.gov/agencies/li | 失业补偿、工伤 | ⚠️ 由 Revenue/官方页指引 |
| Pennsylvania Department of Treasury | pa.gov/agencies/treasury | 无人认领财产 | ⚠️ 未单独深链 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| PA Tax Rates | https://www.pa.gov/agencies/revenue/resources/tax-rates | Revenue | 全税种当前税率（PIT/inheritance/RTT/sales/local/CNIT） |
| File a Business Tax Return (myPATH) | https://www.pa.gov/services/revenue/file-a-business-tax-return | Revenue | CNIT/sales/withholding 等 myPATH 申报 |
| TeleFile | https://www.pa.gov/agencies/revenue/resources/resources-for-businesses/telefile | Revenue | 电话申报（CNIT/withholding/sales/PTA） |
| Corporate Net Income Tax | https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax | Revenue | CNIT 税基与递减表 |
| Corporation Tax Rates | https://www.pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates | Revenue | CNIT 逐年税率表、其他公司税 |
| Act 45 of 2025 (CNIT) | https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax/act-45-of-2025 | Revenue | R&E/QPP/利息脱钩 |
| Make an Inheritance Tax Payment | https://www.pa.gov/services/revenue/make-an-inheritance-tax-payment | Revenue | resident/nonresident 缴纳机关与折扣 |
| Make a Realty Transfer Tax Payment | https://www.pa.gov/services/revenue/make-a-realty-transfer-tax-payment | Revenue | RTT 缴纳方式 |
| Register a Business | https://www.pa.gov/services/dos/register-a-business | DOS | 实体设立、名称预留、表格 |
| Department of State — Business | https://www.pa.gov/agencies/dos/programs/business | DOS | 年报、Subsistence Certificate、BOI 提示 |
| BCCO | https://www.pa.gov/agencies/dos/department-and-offices/bcco | DOS | 公司/慈善登记机关 |
| Annual Report Help Guide (PDF) | https://www.pa.gov/content/dam/copapwp-pagov/en/dos/resources/business/graphics/2024-annual-report-help-guide.pdf | DOS | 年报流程（费用现查） |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证。
- 宾州有 flat PIT + inheritance/estate tax + realty transfer tax + CNIT——多项并存，回答须分层。
- CNIT 有立法递减表与 Act 45 联邦脱钩，禁止记忆单一税率。
- 地方 earned income tax（Act 32）与 Philadelphia/Allegheny 地方销售税须单列，不可当州税。
- 部分搜索结果 URL 为 http，已归一为 https pa.gov。
