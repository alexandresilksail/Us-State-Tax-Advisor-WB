---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# WA Topic Catalog — 华盛顿州主题分区（索引，非规则本身）

本文件是**华盛顿州的分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自本次实际命中的官方服务清单（证据见 `../wa/inventory-log.md`），再补充商业服务机构常见主题。表格内"文件"列路径（如 `wa/xxx.md`）相对 `references/` 目录。

> 三档状态的可机检定义与机检命令以全局索引为准；判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。地方层见 `wa/profile.md`（`local_layer: [local_sales, local_property, local_gross_receipts]`）。华州核心州情：**现行工资所得不征州个税，但 ESSB 6346 自 2028 税年起对高收入征个税（起征额/税率按 DOR 现查）且正面临合宪性诉讼**，另有 B&O 总收入税、capital gains tax、state estate tax（按死亡日期三段：2025 ESSB 5813 提高、2026-07-01 起 ESSB 6347 回调）、WA Cares/Paid Leave。

---

## A. 税务

### A1. 个人所得税（分层：现行工资不征 / ESSB 6346 高收入税 2028 起 / 资本利得税）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 现行工资所得不征州个税 + 2028 起 ESSB 6346 高收入个税（起征额/税率现查） | DOR / IRS（联邦） | wa/income-tax.md | 导航级 |
| Capital gains tax（资本利得税） | DOR | wa/income-tax.md | 导航级 |
| ESSB 6346 可选择 PTE 税（实体层同率） | DOR | wa/income-tax.md, wa/business-tax.md | 导航级 |
| ESSB 6346 合宪性诉讼与废法倡议 | WA 法院 / DOR | wa/income-tax.md | 导航级 |
| 联邦个人所得税层级区分 | IRS（联邦） | wa/income-tax.md | 导航级 |
| 他州 source income 申报（他州层） | 他州机关 | wa/income-tax.md | 导航级 |

### A2. B&O Tax 与商业税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| B&O tax（Business and Occupation，总收入税） | DOR | wa/business-tax.md | 导航级 |
| B&O 50+ 分类与 gross receipts 计算 | DOR | wa/business-tax.md | 导航级 |
| Small Business B&O Tax Credit / MATC（小企业 B&O 抵免） | DOR | wa/business-tax.md, wa/credits-incentives.md | 导航级 |
| 无 corporate income tax | — | wa/business-tax.md | 导航级 |
| Excise Tax Return 申报 | DOR | wa/business-tax.md | 导航级 |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 销售税登记（business license）与 nexus | DOR | wa/sales-use-tax.md | 导航级 |
| 销售税 state + local 组件与税率查询 | DOR | wa/sales-use-tax.md, wa/local-overview.md | 导航级 |
| 使用税（州外采购 / resale permit） | DOR | wa/sales-use-tax.md | 导航级 |
| Marketplace facilitator 代收 | DOR | wa/sales-use-tax.md | 导航级 |
| 数字产品应税性 | DOR | wa/sales-use-tax.md | 导航级 |

### A4. 雇主预扣税与工资相关税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| UI 失业税（ESD）与 experience rating | ESD | wa/employer-payroll.md | 导航级 |
| Paid Leave 雇员预扣 | ESD / Paid Leave WA | wa/employer-payroll.md | 导航级 |
| WA Cares Fund（长期护理） | WA Cares | wa/employer-payroll.md | 导航级 |
| 季度税与工资报告 | ESD | wa/employer-payroll.md | 导航级 |
| 雇佣前 business license（DOR） | DOR | wa/employer-payroll.md, wa/licenses-permits.md | 导航级 |
| 无州个税工资预扣（联邦 withholding 分层） | IRS（联邦） | wa/employer-payroll.md | 导航级 |

### A5. 房产税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 县 assessor 评估 / treasurer 征收 | 县 | wa/property-tax.md | 专题级 |
| Homestead / senior / disabled 减免 | 县 / 州法 | wa/property-tax.md | 导航级 |
| Board of Equalization / Board of Tax Appeals 申诉 | 县 / 州 | wa/property-tax.md | 导航级 |
| Personal property tax（企业动产） | 县 assessor | wa/property-tax.md | 导航级 |

### A6. 遗产税（州层有）、赠与税与信托
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 华州州遗产税（estate tax，按死亡日期三段：2025 ESSB 5813 / 2026 ESSB 6347） | DOR | wa/estate-tax.md | 专题级 |
| 联邦遗产税（联邦层） | IRS | wa/estate-tax.md | 导航级 |
| Fiduciary / 信托与遗产所得税 | IRS / DOR | wa/estate-tax.md | 导航级 |
| 赠与税（联邦补充） | IRS | wa/estate-tax.md | 导航级 |

### A7. 房地产转让税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Real Estate Excise Tax（REET） | DOR / 县 | wa/real-estate-transfer.md | 专题级 |
| REET 表格与豁免 | DOR | wa/real-estate-transfer.md | 导航级 |
| Controlling interest transfer | DOR | wa/real-estate-transfer.md | 导航级 |

### A8. 特别税 / 消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 酒类税与 WSLCB 许可 | DOR / WSLCB | wa/special-taxes.md, wa/licenses-permits.md | 导航级 |
| 大麻税与 WSLCB | DOR / WSLCB | wa/special-taxes.md | 导航级 |
| 烟草税 | DOR | wa/special-taxes.md | 导航级 |
| 燃油税 / IFTA | DOR | wa/special-taxes.md | 导航级 |

### A9. 税务行政与优惠
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 审计 / 罚款利息 / 分期 | DOR / ESD | wa/tax-administration.md | 导航级 |
| 自愿披露（VDA） | DOR | wa/tax-administration.md | 导航级 |
| Board of Tax Appeals 申诉 | BTA（独立机关） | wa/tax-administration.md | 导航级 |
| 就业 / 经济发展激励 | Commerce | wa/credits-incentives.md | 导航级 |

---

## B. 企业注册与合规

### B1. 实体设立与名称
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| LLC / Corporation 设立（CCFS） | SOS | wa/entity-registration.md | 导航级 |
| Registered agent 与 registered office | SOS | wa/entity-registration.md | 导航级 |
| Annual report | SOS | wa/entity-registration.md | 导航级 |
| 名称可用性 / reserved name | SOS | wa/entity-registration.md | 导航级 |
| Foreign registration / dissolution | SOS | wa/entity-registration.md | 导航级 |

### B2. 持续合规与其他
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| UCC financing statement | SOS | wa/other-compliance.md | 导航级 |
| 慈善登记（SOS，非 AG） | SOS | wa/other-compliance.md | 导航级 |
| 无人认领财产（UCP，归 DOR） | DOR | wa/other-compliance.md | 专题级 |
| 记录保存与地址变更 | 多机关 | wa/other-compliance.md | 导航级 |

### B3. 许可与行业监管
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Business Licensing Service（DOR 统一） | DOR | wa/licenses-permits.md | 专题级 |
| 酒牌 / 大麻许可 | WSLCB | wa/licenses-permits.md | 导航级 |
| 专业执照 / 建筑（L&I） | L&I / 委员会 | wa/licenses-permits.md | 导航级 |
| Local B&O tax（城市自征） | 城市 | wa/licenses-permits.md, wa/local-overview.md | 导航级 |

### B4. 联邦层（标注层级，非州法）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| FinCEN BOI（联邦层，非华州州法） | FinCEN | wa/entity-registration.md | 导航级 |
| 联邦 EIN / S election | IRS | wa/entity-registration.md | 导航级 |

---

## C. 地方层
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 地方层总览（无城市所得税） | 县 / DOR | wa/local-overview.md | 导航级 |
| 县房产税 | 县 Assessor / Treasurer | wa/local-overview.md, wa/property-tax.md | 导航级 |
| 销售税地方组件 | DOR | wa/local-overview.md, wa/sales-use-tax.md | 导航级 |
| Local B&O tax（城市自征，DOR 不代征） | 城市 | wa/local-overview.md | 导航级 |

---

## D. 验证与易错点
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 华州特有易错点与复核策略 | 全机关 | wa/verification-notes.md | 专题级 |
| 跨州隔离（无 LLCTA / 无 NY 规则 / 有州遗产税） | 全机关 | wa/verification-notes.md | 导航级 |

---

> 目录外主题走通用流程并在回答末尾标注"不在已建 catalog 内"。
