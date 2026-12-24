---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# TX Topic Catalog — 德州主题分区（索引，非规则本身）

本文件是**德克萨斯州的分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自本次实际命中的官方服务清单（证据见 `../tx/inventory-log.md`），再补充商业服务机构常见主题。表格内"文件"列路径（如 `tx/xxx.md`）相对 `references/` 目录。

> 三档状态的可机检定义与机检命令以全局索引 `../../jurisdictions.yaml` 为准；本分区沿用同一套判据。判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `tx/profile.md`（`local_layer: [local_sales, local_property]`）。德州无州个人所得税（no state individual income tax）为本州核心州情。

---

## A. 税务

### A1. 个人所得税（州层无税）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 德州无州个人所得税（no state income tax） | — / IRS（联邦） | tx/income-tax.md | 专题级 |
| 联邦个人所得税层级区分 | IRS（联邦） | tx/income-tax.md | 导航级 |
| 他州 source income 申报（他州层） | 他州机关 | tx/income-tax.md | 导航级 |

### A2. 企业所得税 / Franchise Tax
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Franchise tax（基于 taxable margin） | Comptroller | tx/business-tax.md | 导航级 |
| No tax due threshold 与 Still 需报告 | Comptroller | tx/business-tax.md | 导航级 |
| Franchise tax reporting / EZ 计算 | Comptroller | tx/business-tax.md | 导航级 |
| S corp / partnership 的 franchise tax 处理 | Comptroller | tx/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Sales tax permit 登记与 nexus 判定 | Comptroller | tx/sales-use-tax.md | 导航级 |
| 地方销售税组件（city / county / special district） | Comptroller | tx/sales-use-tax.md, tx/local-overview.md | 导航级 |
| Sales tax rate locator 按地点查税率 | Comptroller | tx/sales-use-tax.md | 导航级 |
| 使用税（州外采购 / 合格购买者 / 个人申报） | Comptroller | tx/sales-use-tax.md | 导航级 |
| resale / exemption certificate | Comptroller | tx/sales-use-tax.md | 导航级 |
| Marketplace facilitator 代收 | Comptroller | tx/sales-use-tax.md | 导航级 |

### A4. 雇主预扣税与工资相关税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 失业税（UI）总览与登记 | TWC | tx/employer-payroll.md | 导航级 |
| 新雇主税率与 taxable wage limit | TWC | tx/employer-payroll.md | 导航级 |
| 季度工资报告（quarterly wage report） | TWC | tx/employer-payroll.md | 导航级 |
| 新雇员报告（New Hire Reporting） | AG | tx/employer-payroll.md, tx/other-compliance.md | 导航级 |
| 无州 SDI / PFL（联邦 FMLA 除外） | — | tx/employer-payroll.md | 导航级 |
| 雇员 vs 独立承包商分类 | TWC | tx/employer-payroll.md | 导航级 |

### A5. 房产税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 县 appraisal district 评估与征收 | 县 Appraisal District | tx/property-tax.md | 专题级 |
| Homestead / senior / disabled 减免 | 县 / 州宪法 | tx/property-tax.md | 导航级 |
| Protest 与 appraisal review board 申诉 | 县 ARB | tx/property-tax.md | 导航级 |

### A6. 遗产税、赠与税与信托
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州层无独立遗产税 | — / IRS（联邦） | tx/estate-tax.md | 导航级 |
| 联邦遗产税（联邦层） | IRS | tx/estate-tax.md | 导航级 |
| 赠与税（州层无 / 联邦补充） | IRS | tx/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 无州级 documentary transfer tax | — | tx/real-estate-transfer.md | 导航级 |
| 联邦 1031 exchange | IRS | tx/real-estate-transfer.md | 导航级 |
| 县 recorder 记录与费用 | 县 Recorder | tx/real-estate-transfer.md | 导航级 |

### A8. 特别税 / 消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 酒类税与 TABC 许可 | Comptroller / TABC | tx/special-taxes.md, tx/licenses-permits.md | 导航级 |
| 烟草税 | Comptroller | tx/special-taxes.md | 导航级 |
| 燃油税 / IFTA | Comptroller | tx/special-taxes.md | 导航级 |
| Mixed beverage tax | Comptroller | tx/special-taxes.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 审计 / 罚款利息 / 分期 | Comptroller / TWC | tx/tax-administration.md | 导航级 |
| 自愿披露（VDA） | Comptroller | tx/tax-administration.md | 导航级 |
| 听证与申诉 | Comptroller | tx/tax-administration.md | 导航级 |
| Franchise tax credits / 销售税豁免 | Comptroller | tx/credits-incentives.md | 导航级 |
| 就业 / 研发 / 资本投资激励 | EDC / 地方 | tx/credits-incentives.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立与名称
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| LLC / Corporation 设立（Certificate of Formation） | SOS | tx/entity-registration.md | 导航级 |
| Registered agent 与 registered office | SOS | tx/entity-registration.md | 导航级 |
| 名称可用性 / reserved name | SOS | tx/entity-registration.md | 导航级 |
| 设立后税务账户联动（franchise / sales tax） | SOS / Comptroller | tx/entity-registration.md | 导航级 |
| Foreign qualification / withdrawal / termination | SOS | tx/entity-registration.md | 导航级 |

### B2. 持续合规与其他
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| UCC financing statement | SOS | tx/other-compliance.md | 导航级 |
| 商标 / service mark | SOS | tx/other-compliance.md | 导航级 |
| 无人认领财产（Unclaimed Property） | Comptroller | tx/other-compliance.md | 专题级 |
| 记录保存（4 年）与地址变更 | 多机关 | tx/other-compliance.md | 导航级 |

### B3. 许可与行业监管
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 地方 / 州营业许可分层 | city / county | tx/licenses-permits.md | 导航级 |
| 酒牌 | TABC | tx/licenses-permits.md | 导航级 |
| 专业执照（医疗 / 法律 / 承包） | 各专业委员会 | tx/licenses-permits.md | 导航级 |

### B4. 联邦层（标注层级，非州法）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| FinCEN BOI（联邦层，非德州州法） | FinCEN | tx/entity-registration.md | 导航级 |
| 联邦 EIN / S election | IRS | tx/entity-registration.md | 导航级 |

---

## C. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 地方层总览（无城市所得税） | 县 / Comptroller | tx/local-overview.md | 导航级 |
| 县房产税 | 县 Appraisal District | tx/local-overview.md, tx/property-tax.md | 导航级 |
| 地方销售税附加组件 | Comptroller | tx/local-overview.md, tx/sales-use-tax.md | 导航级 |
| 地方商业执照 | city / county | tx/local-overview.md | 导航级 |

---

## D. 验证与易错点
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 德州特有易错点与复核策略 | 全机关 | tx/verification-notes.md | 专题级 |
| 跨州隔离（无 LLCTA / 无 NY 规则） | 全机关 | tx/verification-notes.md | 导航级 |

---

> 目录外主题走通用流程并在回答末尾标注"不在已建 catalog 内"。
