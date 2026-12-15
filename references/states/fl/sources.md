---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# FL Sources — 佛罗里达州官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单域名（irs.gov / fincen.gov / ssa.gov / dol.gov / congress.gov / govinfo.gov）可作关键结论来源。
> 访问日期：2026-12-11。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| Department of Revenue（DOR） | floridarevenue.com | 销售使用税、corporate income tax、reemployment tax、documentary stamp tax、房产税监督、VDA | ✅ WebSearch 命中多个权威深链 |
| Department of State / Division of Corporations | dos.myflorida.com（Sunbiz.org） | 实体设立（New Florida LLC/Inc）、名称、annual report、UCC、fictitious name | ✅ WebSearch 命中权威页 |
| Department of Commerce | floridacommerce.com | 就业服务、失业保险申领与上诉（RECONNECT） | ✅ 域名确认 |
| DBPR | myfloridalicense.com | 专业/行业许可、酒牌 | ✅ 域名确认 |
| Attorney General | myfloridalegal.com | 慈善登记 | 州级机关，未单独深链 |
| Department of Health / OMMU | floridahealth.gov | 医疗大麻许可 | ⚠️ 页面未验证 → 大麻主题标导航级 |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| General Tax Administration | https://floridarevenue.com/taxes/pages/default.aspx | DOR | 税务总入口（销售税、CIT、reemployment tax 等） |
| New Business Start-Up Kit | https://floridarevenue.com/taxes/businesses/Pages/newbusiness_startup.aspx | DOR | 新企业税种概览（含 corporate income tax、reemployment、sales tax、new hire） |
| Florida Sales and Use Tax | https://floridarevenue.com/taxes/taxesfees/Pages/sales_tax.aspx | DOR | 销售税登记、nexus/remote、resale certificate、申报 |
| Discretionary Sales Surtax | https://floridarevenue.com/taxes/taxesfees/pages/discretionary.aspx | DOR | 县级附加税、征收规则、税率范围 |
| eFile & Pay Sales & Use Tax | https://floridarevenue.com/taxes/eservices/Pages/sutlogin.aspx | DOR | 2025-12 新申报系统公告 |
| Reemployment Tax | https://floridarevenue.com/taxes/rt | DOR | 失业税概览、新雇主利率、liable 判定 |
| Reemployment Additional Topics | https://floridarevenue.com/taxes/taxesfees/Pages/rt_addtl_topics.aspx | DOR | 地址变更、自愿覆盖、new hire、申诉、PEO |
| eFile Reemployment Tax | https://floridarevenue.com/taxes/eservices/pages/rtlogin.aspx | DOR | 2027 税率与 E-Verify 认证公告 |
| Division of Corporations (Sunbiz) | https://dos.myflorida.com/sunbiz | DOS | 实体设立、年报、status、BOI 联邦提示 |
| Sunbiz Entity Search | https://dos.myflorida.com/sunbiz/search/ | DOS | 实体查询 |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查上述官方页并交叉验证（见 `../../shared/verification-protocol.md`）。
- 佛州无州个人所得税，但对企业所得征 corporate income tax——两者不矛盾，回答须区分层级与税种。
- 大麻（OMMU）页面本次未验证，相关主题标导航级/待核实，不得编造细节。
- 部分搜索结果 URL 带 `?force_isolation=true` 等参数，保留干净路径。
