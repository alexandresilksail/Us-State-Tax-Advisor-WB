---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# PA Topic Catalog — 宾州主题分区（索引，非规则本身）

本文件是**宾州分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自本次实际命中的官方服务清单（证据见 `../pa/inventory-log.md`）。表格内“文件”列路径相对 `references/` 目录。

> 三档状态判据与机检命令以全局索引为准；本分区沿用同一套判据。判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `pa/profile.md`（`local_layer: [city_income, occupational_license, local_sales, local_property, local_transfer]`）。宾州**有 flat PIT + inheritance/estate tax + realty transfer tax + CNIT**，地方有 earned income tax（Act 32）与 Philly/Allegheny 地方销售税。

---

## A. 税务

### A1. 个人所得税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania personal income tax 居民认定 | Revenue | pa/income-tax.md | 专题级 |
| PA NJ reciprocal agreement 跨州通勤 | Revenue | pa/income-tax.md | 导航级 |
| Local earned income tax 关系 | 地方/Revenue | pa/income-tax.md, pa/local-overview.md | 导航级 |
| 联邦个人所得税层级区分 | IRS | pa/income-tax.md | 导航级 |

### A2. 公司税 / Business tax
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania corporate net income tax CNIT | Revenue | pa/business-tax.md | 导航级 |
| PA Act 45 of 2025 CNIT 脱钩 | Revenue | pa/business-tax.md | 导航级 |
| Gross Receipts / Financial Institutions Tax | Revenue | pa/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania sales and use tax 登记 | Revenue | pa/sales-use-tax.md | 专题级 |
| Philadelphia Allegheny local sales tax | Revenue/地方 | pa/sales-use-tax.md, pa/local-overview.md | 导航级 |
| 远程卖家 / nexus | Revenue | pa/sales-use-tax.md | 导航级 |

### A4. 雇主预扣与工资税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania employer withholding | Revenue | pa/employer-payroll.md | 专题级 |
| Pennsylvania unemployment compensation L&I | L&I | pa/employer-payroll.md | 导航级 |
| Workers' compensation L&I | L&I | pa/employer-payroll.md | 导航级 |

### A5. 房产税（地方层）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania property tax 地方征收 | 地方/Revenue | pa/property-tax.md | 专题级 |
| Homestead Farmstead exclusion | 地方/Revenue | pa/property-tax.md | 导航级 |

### A6. 遗产与继承税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania inheritance and estate tax | Revenue | pa/estate-tax.md | 专题级 |
| Nonresident inheritance tax | Revenue | pa/estate-tax.md | 导航级 |
| 联邦 estate tax 层级区分 | IRS | pa/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania realty transfer tax | Revenue | pa/real-estate-transfer.md | 专题级 |
| Philadelphia transfer tax share | 地方/Revenue | pa/real-estate-transfer.md | 导航级 |

### A8. 特别税/消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania cigarette tax | Revenue | pa/special-taxes.md | 导航级 |
| Pennsylvania motor fuel tax | Revenue | pa/special-taxes.md | 导航级 |
| Pennsylvania liquor tax | Revenue | pa/special-taxes.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania tax audit appeal | Revenue | pa/tax-administration.md | 导航级 |
| Pennsylvania tax credit incentive | Revenue/DCED | pa/credits-incentives.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania LLC formation registered office | DOS | pa/entity-registration.md | 导航级 |
| Pennsylvania annual report | DOS | pa/entity-registration.md | 导航级 |
| Fictitious name / foreign association | DOS | pa/entity-registration.md | 导航级 |
| Federal FinCEN BOI（联邦层） | FinCEN | pa/entity-registration.md | 导航级 |

### B2. 许可与持续合规
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania professional license / PLCB | 多机关 | pa/licenses-permits.md | 导航级 |
| Pennsylvania UCC filing | DOS | pa/other-compliance.md | 导航级 |
| Pennsylvania unclaimed property（Treasury） | Treasury | pa/other-compliance.md | 导航级 |

### B3. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Pennsylvania local tax overview 无城市所得税但有 EIT | 地方 | pa/local-overview.md | 专题级 |
| Local earned income tax Act 32 | 地方 | pa/local-overview.md | 导航级 |

---

## C. 验证与易错点
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 宾州特有易错点与复核策略 | 全机关 | pa/verification-notes.md | 专题级 |
| 跨州隔离（无 NY 城市税/无 LLCTA） | 全机关 | pa/verification-notes.md | 导航级 |

---

> 目录外主题走通用流程并在回答末尾标注“不在已建 catalog 内”。
