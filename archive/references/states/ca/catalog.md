---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# CA Topic Catalog — 加州主题分区（索引，非规则本身）

本文件是**加利福尼亚州的分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自试点与本次实际打开的官方服务清单（证据见 `../ca/inventory-log.md`），再补充商业服务机构常见主题。表格内"文件"列路径（如 `ca/xxx.md`）相对 `references/` 目录。

> 三档状态的可机检定义与机检命令以全局索引 `../../jurisdictions.yaml` 为准；本分区沿用同一套判据。判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `ca/profile.md`（`local_layer: [local_sales, local_property, local_transfer]`）。

---

## A. 税务

### A1. 个人所得税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 居民 / nonresident / part-year 申报判定 | FTB | ca/income-tax.md | 导航级 |
| Domicile 与 statutory resident 认定（加州停留天数规则） | FTB | ca/income-tax.md | 导航级 |
| 州与地方税叠加（加州无 NYC 式城市税） | FTB / 地方 | ca/income-tax.md, ca/local-overview.md | 导航级 |
| 预缴 estimated tax 与 withholding | FTB / EDD | ca/income-tax.md, ca/employer-payroll.md | 导航级 |
| 个人类抵免（见 A9） | FTB | ca/credits-incentives.md | 导航级 |
| 使用税在个人所得税表申报（个人购买） | FTB / CDTFA | ca/income-tax.md, ca/sales-use-tax.md | 导航级 |

### A2. 企业所得税 / 特许经营税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Corporation tax / franchise tax | FTB | ca/business-tax.md | 导航级 |
| LLC annual fee / LLC fee | FTB | ca/business-tax.md | 导航级 |
| S corp 州级选择（conformity） | FTB | ca/business-tax.md | 导航级 |
| Pass-through entity elective tax（SB 94） | FTB | ca/business-tax.md, ca/credits-incentives.md | 导航级 |
| apportionment / sourcing | FTB | ca/business-tax.md | 导航级 |
| 最低税额 / 固定费 | FTB | ca/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Seller's permit 登记与 engaged in business 判定 | CDTFA | ca/sales-use-tax.md | 导航级 |
| 销售税三组件（state / local / district） | CDTFA | ca/sales-use-tax.md, ca/local-overview.md | 专题级 |
| 使用税（合格购买者 / 州外采购 / 个人申报） | CDTFA / FTB | ca/sales-use-tax.md | 导航级 |
| 数字产品应税性（SB 122，2027 起） | CDTFA | ca/sales-use-tax.md | 导航级 |
| nexus / marketplace facilitator | CDTFA | ca/sales-use-tax.md | 导航级 |
| 免税证明 / 转售证 | CDTFA | ca/sales-use-tax.md | 导航级 |
| 地方附加税与 district tax 归集 | CDTFA / 地方 | ca/sales-use-tax.md, ca/local-overview.md | 导航级 |

### A4. 雇主预扣税与工资相关税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 雇主工资税总览（UI / ETT / SDI / PIT） | EDD | ca/employer-payroll.md | 导航级 |
| 应税工资计算（UI / ETT / SDI） | EDD | ca/employer-payroll.md | 导航级 |
| SDI 与 PFL 预扣 | EDD | ca/employer-payroll.md | 导航级 |
| PIT withholding 与存款时间表 | EDD | ca/employer-payroll.md | 导航级 |
| ABC Test 雇员 vs 承包商分类 | EDD / DIR | ca/employer-payroll.md | 导航级 |
| DE 9 / DE 9C 季度申报 | EDD | ca/employer-payroll.md | 导航级 |

### A5. 房产税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Prop 13 评估限制与 base year | 县 Assessor / BOE | ca/property-tax.md | 导航级 |
| 县评估与征收 | 县 Assessor / Tax Collector | ca/property-tax.md | 导航级 |
| 减免（homestead / senior / disabled） | 县 / FTB | ca/property-tax.md | 导航级 |
| 申诉（assessment appeal / BOE） | BOE | ca/property-tax.md | 导航级 |

### A6. 遗产税、赠与税与信托
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州层遗产税状况（加州无独立州遗产税） | FTB | ca/estate-tax.md | 导航级 |
| 联邦遗产税（联邦层，IRS 管辖） | IRS | ca/estate-tax.md | 导航级 |
| Fiduciary / 信托与遗产所得税 | FTB | ca/estate-tax.md | 导航级 |
| 赠与税（州层无 / 联邦补充） | FTB / IRS | ca/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Documentary transfer tax（县征收） | 县 Recorder | ca/real-estate-transfer.md | 导航级 |
| 州层转让税与 place of sale | FTB | ca/real-estate-transfer.md | 导航级 |
| 转让表格与免税情形 | 县 Recorder | ca/real-estate-transfer.md | 导航级 |

### A8. 特别税 / 消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 酒类税 | CDTFA / ABC | ca/special-taxes.md, ca/licenses-permits.md | 导航级 |
| 烟草 / vape 税 | CDTFA | ca/special-taxes.md | 导航级 |
| 燃油税 / IFTA | CDTFA | ca/special-taxes.md | 导航级 |
| 大麻税（DCC 受限） | CDTFA / DCC | ca/special-taxes.md, ca/licenses-permits.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 审计 / 罚款利息 / 分期 | 各征收机关 | ca/tax-administration.md | 导航级 |
| 自愿披露（CDTFA VDA） | CDTFA | ca/tax-administration.md | 专题级 |
| 异议 / Petition for Redetermination | CDTFA / FTB | ca/tax-administration.md | 导航级 |
| California Competes / 研发抵免 | FTB / GO-Biz | ca/credits-incentives.md | 导航级 |
| PTE elective tax 相关抵免 | FTB | ca/credits-incentives.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立与名称
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| LLC / Corporation 设立 | SOS | ca/entity-registration.md | 导航级 |
| 名称可用性 / name reservation | SOS | ca/entity-registration.md | 导航级 |
| Statement of Information（年报/双年报） | SOS | ca/entity-registration.md | 导航级 |
| Registered agent 与法定地址 | SOS | ca/entity-registration.md | 导航级 |
| Foreign qualification / withdrawal / dissolution | SOS | ca/entity-registration.md | 导航级 |
| UCC financing statement | SOS | ca/other-compliance.md | 导航级 |
| 州商标 / 服务标记 | SOS | ca/other-compliance.md | 导航级 |

### B2. 联邦衔接（联邦层）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| EIN | IRS | ca/entity-registration.md | 导航级 |
| S 选择（联邦表格） | IRS | ca/entity-registration.md | 导航级 |
| 联邦 FinCEN BOI（联邦层，独立于州注册） | FinCEN | ca/entity-registration.md, ca/verification-notes.md | 专题级 |
| 无州级 LLCTA（加州无对应法） | — | ca/entity-registration.md, ca/profile.md | 导航级 |

### B3. 商业服务机构常见主题 `[商业服务机构常见]`
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 合规日历管理 | 无（服务） | ca/other-compliance.md | 导航级 |
| 银行开户文件包 | 银行 / SOS | ca/entity-registration.md | 导航级 |

---

## C. 许可与行业监管

### C1. 综合与行业许可
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 综合营业许可（city / county） | 地方 | ca/licenses-permits.md | 导航级 |
| 酒牌（制造/批发/零售） | ABC | ca/licenses-permits.md | 导航级 |
| 大麻许可（DCC 受限 → 待核实） | DCC | ca/licenses-permits.md | 导航级 |
| 承包商 / 专业执照 | DIR / CSLB | ca/licenses-permits.md | 导航级 |
| 餐饮 / 食品许可 | 地方 / 州 | ca/licenses-permits.md | 导航级 |
| 工伤 / public works / Cal/OSHA | DIR | ca/licenses-permits.md | 导航级 |

### C2. 慈善与非营利
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 慈善募捐登记与年报（CT-1 / RRF-1） | AG Charities | ca/other-compliance.md | 导航级 |
| Renewal / delinquency / dissolution | AG Charities | ca/other-compliance.md | 导航级 |

---

## D. 其他持续合规

### D1. 记录与财产
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Unclaimed property / escheat | State Controller | ca/other-compliance.md | 导航级 |
| 记录保存（CDTFA ≥4 年） | CDTFA | ca/other-compliance.md | 导航级 |
| 地址与联系人变更（多机关） | 各机关 | ca/other-compliance.md | 导航级 |
| 房产税（见 A5） | 县 Assessor | ca/property-tax.md | 导航级 |

### D2. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 地方层总览（无城市所得税 / district tax / 县房产税） | 地方 / CDTFA | ca/local-overview.md | 导航级 |
| 地方商业执照 | city / county | ca/local-overview.md | 导航级 |

---

## 覆盖统计（CA 分区）
- 一级大类：A 税务、B 企业注册与合规、C 许可与行业监管、D 其他持续合规。
- 地方层：无城市所得税层。
- 州专属法：无（联邦 BOI 属联邦层，不迁移 LLCTA）。
- 来源难点：DCC（大麻）页面受限 → 导航级/待核实；CDTFA/EDD 直抓有拦截 → 用 WebSearch 命中官方 PDF/深链（见 inventory-log）。

## 重评 / 机检记录
- 2026-12-11：分区建立，表格主题基于试点 + 本次官方清单；专项主题文件为 16 基础 + 1 地方层（`local-overview.md`）。
- 机检见全局 `../../jurisdictions.yaml`；`专题级` 行须通过 `evals/scripts/validate_catalog.py` 的 ≥2 深链 + 易错点 + 第二来源 + 多词命中判据。
