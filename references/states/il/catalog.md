---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# IL Topic Catalog — 伊州主题分区（索引，非规则本身）

本文件是**伊州分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自本次实际命中的官方服务清单（证据见 `../il/inventory-log.md`）。表格内“文件”列路径相对 `references/` 目录。

> 三档状态判据与机检命令以全局索引为准；本分区沿用同一套判据。判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `il/profile.md`（`local_layer: [local_sales, local_property, local_transfer]`）。伊州**有州个税与州遗产税**，UI 归 IDES。

---

## A. 税务

### A1. 个人所得税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois individual income tax 居民认定 | IDOR | il/income-tax.md | 导航级 |
| Illinois individual income tax（单一 flat 税率，无分级） | IDOR | il/income-tax.md | 导航级 |
| IL-1040 申报与 estimated payment | IDOR | il/income-tax.md | 导航级 |
| 联邦个人所得税层级区分 | IRS（联邦） | il/income-tax.md | 导航级 |

### A2. 企业所得税 / Business tax
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois corporate income tax | IDOR | il/business-tax.md | 专题级 |
| Partnership / S corp pass-through 州级处理 | IDOR | il/business-tax.md | 导航级 |
| MyTax REG-1 新企业税务注册 | IDOR | il/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois sales and use tax 登记与申报 | IDOR | il/sales-use-tax.md | 专题级 |
| Certificate of Resale CRT-61 | IDOR | il/sales-use-tax.md | 导航级 |
| 远程卖家 / marketplace nexus | IDOR | il/sales-use-tax.md | 导航级 |
| 地方 home rule 销售税附加 | IDOR/地方 | il/sales-use-tax.md, il/local-overview.md | 导航级 |

### A4. 雇主预扣与失业税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois employer withholding | IDOR | il/employer-payroll.md | 导航级 |
| Illinois unemployment insurance UI-3/40 | IDES | il/employer-payroll.md | 导航级 |
| IDES 新雇主 UI contribution rate | IDES | il/employer-payroll.md | 导航级 |
| 联邦 FICA/FUTA 层级区分 | IRS/DOL | il/employer-payroll.md | 导航级 |

### A5. 房产税（地方层）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois property tax 无州房产税 | 县/IDOR | il/property-tax.md | 专题级 |
| County assessor equalization exemption | 县 | il/property-tax.md | 导航级 |
| Property tax appeal board of review | 县 | il/property-tax.md | 导航级 |

### A6. 遗产税（州层存在）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois state estate tax 州遗产税 | IDOR | il/estate-tax.md | 专题级 |
| 联邦 estate tax 层级区分 | IRS | il/estate-tax.md | 导航级 |
| Nonresident decedent 伊州财产 | IDOR | il/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois Real Estate Transfer Tax PTAX-203 | IDOR | il/real-estate-transfer.md | 专题级 |
| Chicago real property transfer tax 7551 | Chicago | il/real-estate-transfer.md, il/local-overview.md | 导航级 |
| County transfer tax stamp | 县/IDOR | il/real-estate-transfer.md | 导航级 |

### A8. 特别税/消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois liquor gallonage tax | IDOR | il/special-taxes.md | 导航级 |
| Illinois motor fuel tax IFTA | IDOR | il/special-taxes.md | 导航级 |
| Illinois cannabis tax | IDOR | il/special-taxes.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois tax audit appeal | IDOR | il/tax-administration.md | 专题级 |
| Illinois EITC 与税收优惠 | IDOR/DCEO | il/credits-incentives.md | 专题级 |
| Tax amnesty / installment | IDOR | il/tax-administration.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois LLC formation registered agent | SOS | il/entity-registration.md | 导航级 |
| Illinois annual report LLC Corp | SOS | il/entity-registration.md | 导航级 |
| Foreign qualification / termination | SOS | il/entity-registration.md | 导航级 |
| Federal FinCEN BOI（联邦层） | FinCEN | il/entity-registration.md | 导航级 |

### B2. 许可与持续合规
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois professional license IDFPR | IDFPR | il/licenses-permits.md | 导航级 |
| Illinois UCC filing | SOS | il/other-compliance.md | 导航级 |
| Illinois unclaimed property（State Treasurer） | Treasurer | il/other-compliance.md | 导航级 |

### B3. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Illinois local tax overview 无城市所得税 | 县/市 | il/local-overview.md | 专题级 |
| Chicago home rule tax | Chicago | il/local-overview.md | 导航级 |
| Cook County property tax | 县 | il/local-overview.md, il/property-tax.md | 导航级 |

---

## C. 验证与易错点
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 伊州特有易错点与复核策略 | 全机关 | il/verification-notes.md | 专题级 |
| 跨州隔离（无 NY 城市税/无 LLCTA） | 全机关 | il/verification-notes.md | 导航级 |

---

> 目录外主题走通用流程并在回答末尾标注“不在已建 catalog 内”。
