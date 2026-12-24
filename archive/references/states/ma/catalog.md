---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# MA Topic Catalog — 麻州主题分区（索引，非规则本身）

本文件是**麻州分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自本次实际命中的官方服务清单（证据见 `../ma/inventory-log.md`）。表格内“文件”列路径相对 `references/` 目录。

> 三档状态判据与机检命令以全局索引为准；本分区沿用同一套判据。判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `ma/profile.md`（`local_layer: [local_property]`）。麻州**有州个税（含 surtax）与州遗产税**，UI=DUA / workers' comp=DIA / PFML 分立。

---

## A. 税务

### A1. 个人所得税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts personal income tax 居民认定 | DOR | ma/income-tax.md | 导航级 |
| Massachusetts high-income surtax 高收入附加 | DOR | ma/income-tax.md | 导航级 |
| 资本利得与利息股息专门税率 | DOR | ma/income-tax.md | 导航级 |
| 联邦个人所得税层级区分 | IRS（联邦） | ma/income-tax.md | 导航级 |

### A2. 公司税 / Business tax
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts corporate excise | DOR | ma/business-tax.md | 专题级 |
| Pass-through entity PTE tax | DOR | ma/business-tax.md | 导航级 |
| LLC/partnership 州级分类 | DOR | ma/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts sales and use tax 登记 | DOR | ma/sales-use-tax.md | 专题级 |
| Resale certificate 验证 | DOR | ma/sales-use-tax.md | 导航级 |
| 远程卖家 / marketplace nexus | DOR | ma/sales-use-tax.md | 导航级 |
| Sales tax on meals / local option | DOR/地方 | ma/sales-use-tax.md, ma/local-overview.md | 导航级 |

### A4. 雇主预扣与工资税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts employer withholding | DOR | ma/employer-payroll.md | 导航级 |
| Massachusetts unemployment insurance DUA | DUA | ma/employer-payroll.md | 导航级 |
| Workers' compensation DIA | DIA | ma/employer-payroll.md | 导航级 |
| Paid Family and Medical Leave PFML | PFML | ma/employer-payroll.md | 导航级 |

### A5. 房产税（地方层）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts municipal property tax | 地方/DOR | ma/property-tax.md | 专题级 |
| Classification exemption abatement | 地方 | ma/property-tax.md | 导航级 |
| Appellate Tax Board | 州法院 | ma/property-tax.md | 导航级 |

### A6. 遗产税（州层存在）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts estate tax 州遗产税 | DOR | ma/estate-tax.md | 专题级 |
| M-706 申报（按死亡日期） | DOR | ma/estate-tax.md | 导航级 |
| 联邦 estate tax 层级区分 | IRS | ma/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts deeds excise 转让消费税 | DOR/Registry | ma/real-estate-transfer.md | 专题级 |
| 地方 transfer fee | 地方 | ma/real-estate-transfer.md | 导航级 |

### A8. 特别税/消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts room occupancy excise | DOR | ma/special-taxes.md | 导航级 |
| Cigarette / tobacco / vaping excise | DOR | ma/special-taxes.md | 导航级 |
| Motor fuel / marijuana excise | DOR | ma/special-taxes.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts tax audit abatement appeal | DOR | ma/tax-administration.md | 专题级 |
| Massachusetts EITC 与优惠 | DOR | ma/credits-incentives.md | 专题级 |
| Payment agreement / PRO | DOR | ma/tax-administration.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts LLC Certificate of Organization | Secretary | ma/entity-registration.md | 导航级 |
| Massachusetts annual report resident agent | Secretary | ma/entity-registration.md | 导航级 |
| Foreign entity registration | Secretary | ma/entity-registration.md | 导航级 |
| Federal FinCEN BOI（联邦层） | FinCEN | ma/entity-registration.md | 导航级 |

### B2. 许可与持续合规
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts professional license / ABCC / CCC | 多机关 | ma/licenses-permits.md | 导航级 |
| Massachusetts UCC filing | Secretary | ma/other-compliance.md | 导航级 |
| Massachusetts unclaimed property（Treasurer） | Treasurer | ma/other-compliance.md | 导航级 |

### B3. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Massachusetts local tax overview 无城市所得税 | 地方 | ma/local-overview.md | 专题级 |
| Local option meals / room excise | 地方 | ma/local-overview.md | 导航级 |
| City/town property tax | 地方 | ma/local-overview.md, ma/property-tax.md | 导航级 |

---

## C. 验证与易错点
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 麻州特有易错点与复核策略 | 全机关 | ma/verification-notes.md | 专题级 |
| 跨州隔离（无 NY 城市税/无 LLCTA） | 全机关 | ma/verification-notes.md | 导航级 |

---

> 目录外主题走通用流程并在回答末尾标注“不在已建 catalog 内”。
