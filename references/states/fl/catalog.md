---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# FL Topic Catalog — 佛州主题分区（索引，非规则本身）

本文件是**佛罗里达州的分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自本次实际命中的官方服务清单（证据见 `../fl/inventory-log.md`），再补充商业服务机构常见主题。表格内"文件"列路径（如 `fl/xxx.md`）相对 `references/` 目录。

> 三档状态的可机检定义与机检命令以全局索引 `../../jurisdictions.yaml` 为准；本分区沿用同一套判据。判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `fl/profile.md`（`local_layer: [local_sales, local_property]`）。佛州无州个人所得税（no state individual income tax）为本州核心州情；reemployment tax 归 DOR。

---

## A. 税务

### A1. 个人所得税（州层无税）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 佛罗里达州无州个人所得税（no state income tax） | — / IRS（联邦） | fl/income-tax.md | 导航级 |
| 联邦个人所得税层级区分 | IRS（联邦） | fl/income-tax.md | 导航级 |
| 他州 source income 申报（他州层） | 他州机关 | fl/income-tax.md | 导航级 |

### A2. 企业所得税 / Corporate Income Tax
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Corporate income tax / franchise tax（DOR） | DOR | fl/business-tax.md | 专题级 |
| 申报门槛与 apportionment | DOR | fl/business-tax.md | 导航级 |
| S corp / partnership 的州级处理 | DOR | fl/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 销售税登记与 remote seller / nexus（DOR） | DOR | fl/sales-use-tax.md | 导航级 |
| Discretionary sales surtax（县级附加税） | DOR | fl/sales-use-tax.md, fl/local-overview.md | 导航级 |
| Tourist development tax（旅游发展税） | DOR / 县 | fl/sales-use-tax.md, fl/local-overview.md | 导航级 |
| Annual resale certificate / 转售证 | DOR | fl/sales-use-tax.md | 导航级 |
| 2025-12 新 eFile and Pay 系统 | DOR | fl/sales-use-tax.md | 导航级 |
| Marketplace provider 代收 | DOR | fl/sales-use-tax.md | 导航级 |

### A4. 雇主预扣税与工资相关税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Reemployment tax（失业税，归 DOR） | DOR | fl/employer-payroll.md | 导航级 |
| 新雇主税率与 taxable wage base | DOR | fl/employer-payroll.md | 导航级 |
| New Hire Reporting（归 DOR，20 天） | DOR | fl/employer-payroll.md, fl/other-compliance.md | 导航级 |
| 失业保险申领（Department of Commerce） | Commerce | fl/employer-payroll.md | 导航级 |
| 无州 SDI / PFL（联邦 FMLA 除外） | — | fl/employer-payroll.md | 导航级 |
| E-Verify 认证要求 | DOR | fl/employer-payroll.md | 导航级 |

### A5. 房产税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 县 property appraiser 评估 / tax collector 征收 | 县 | fl/property-tax.md | 导航级 |
| Homestead / Save Our Homes / senior / disabled 减免 | 县 / 州宪法 | fl/property-tax.md | 导航级 |
| Property tax appeal | 县 | fl/property-tax.md | 导航级 |

### A6. 遗产税、赠与税与信托
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州层无独立遗产税 | — / IRS（联邦） | fl/estate-tax.md | 导航级 |
| 联邦遗产税（联邦层） | IRS | fl/estate-tax.md | 导航级 |
| 赠与税（州层无 / 联邦补充） | IRS | fl/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Documentary stamp tax（DOR） | DOR | fl/real-estate-transfer.md | 专题级 |
| Intangible tax（mortgage） | DOR | fl/real-estate-transfer.md | 导航级 |
| 县 recorder 记录与免税情形 | 县 / DOR | fl/real-estate-transfer.md | 导航级 |

### A8. 特别税 / 消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 酒类税与 DBPR 酒牌 | DOR / DBPR | fl/special-taxes.md, fl/licenses-permits.md | 导航级 |
| Tourist development tax | DOR / 县 | fl/special-taxes.md | 导航级 |
| 烟草税 | DOR | fl/special-taxes.md | 导航级 |
| 燃油税 / IFTA | DOR | fl/special-taxes.md | 导航级 |
| Solid waste / prepaid wireless fee | DOR | fl/special-taxes.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 审计 / 罚款利息 / 分期 | DOR | fl/tax-administration.md | 导航级 |
| 自愿披露（VDA） | DOR | fl/tax-administration.md | 导航级 |
| 抗议与听证（protest / hearing） | DOR | fl/tax-administration.md | 导航级 |
| Corporate tax credits / sales tax exemption | DOR | fl/credits-incentives.md | 导航级 |
| 就业 / 经济发展激励（QTI） | FloridaCommerce | fl/credits-incentives.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立与名称
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| LLC / Corporation 设立（Sunbiz） | Division of Corporations | fl/entity-registration.md | 导航级 |
| Registered agent 与 registered office | DOS | fl/entity-registration.md | 导航级 |
| Annual report（年报） | DOS | fl/entity-registration.md | 导航级 |
| 名称可用性 / fictitious name（DBA） | DOS | fl/entity-registration.md | 导航级 |
| Foreign qualification / dissolution | DOS | fl/entity-registration.md | 导航级 |

### B2. 持续合规与其他
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| UCC financing statement | DOS | fl/other-compliance.md | 导航级 |
| 慈善登记（AG） | AG | fl/other-compliance.md | 导航级 |
| 无人认领财产（Unclaimed Property） | Dept. of Financial Services | fl/other-compliance.md | 专题级 |
| 记录保存与地址变更 | 多机关 | fl/other-compliance.md | 导航级 |

### B3. 许可与行业监管
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| DBPR 专业/行业许可 | DBPR | fl/licenses-permits.md | 导航级 |
| 酒牌 | DBPR | fl/licenses-permits.md | 导航级 |
| 大麻许可（OMMU，页面受限） | DOH / OMMU | fl/licenses-permits.md | 导航级 |

### B4. 联邦层（标注层级，非州法）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| FinCEN BOI（联邦层，非佛州州法） | FinCEN | fl/entity-registration.md | 导航级 |
| 联邦 EIN / S election | IRS | fl/entity-registration.md | 导航级 |

---

## C. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 地方层总览（无城市所得税） | 县 / DOR | fl/local-overview.md | 专题级 |
| 县房产税 | 县 Property Appraiser | fl/local-overview.md, fl/property-tax.md | 导航级 |
| Discretionary sales surtax（县附加） | DOR | fl/local-overview.md, fl/sales-use-tax.md | 导航级 |
| 地方商业执照 | city / county | fl/local-overview.md | 导航级 |

---

## D. 验证与易错点
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 佛州特有易错点与复核策略 | 全机关 | fl/verification-notes.md | 专题级 |
| 跨州隔离（无 LLCTA / 无 NY 规则） | 全机关 | fl/verification-notes.md | 导航级 |

---

> 目录外主题走通用流程并在回答末尾标注"不在已建 catalog 内"。
