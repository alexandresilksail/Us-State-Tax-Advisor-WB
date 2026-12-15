---
last_verified: 2026-12-09
review_by: "2027-09-15"
watch: "地方税种与税率、申报表版本、与州级申报的合并/分离关系"
---

# NY Local Layer — NYC 与 Yonkers 等地方层汇总与交叉指引

## 概述
本文件汇总纽约州的地方层规则，主要用于防止"州层 vs 地方层"混淆。NYC 是最复杂的地方层（独立企业所得税 + 个人所得税附加 + 消费税 + 多机关许可）；Yonkers 有独立个人所得税。不含具体税率 / 门槛 / 截止日。

## 负责机关
- NYC Department of Finance（DOF）：地方税（企业税、个人所得税附加、消费税、转让税、抵押登记税）。
- NYC 其他机关：DCWP（消费者与工人保护 / 一般商业执照）、Buildings（分区 / 入住证书 / 标牌）、Fire、Health、BIC（Business Integrity Commission）、Taxi and Limousine Commission。
- Yonkers 对应地方机关（所得税与许可，须在官网核实）。
- 州层：DTF（NYC / Yonkers 表单入口）作为交叉核对来源。

## 关键概念（回答时逐项核实）

### NYC 企业所得税（NYC DOF）
- Business corporation tax（BCT）：https://www.nyc.gov/site/finance/business/business-corporation-tax.page
- General corporation tax（GCT）：主要适用于 S corp / qualified subchapter S subsidiaries；本次检索见官方表述"NYC does not have an S corporation election and does not recognize a NY State S corporation election"（须核实最新表述）。
- Unincorporated business tax（UBT）：适用于个人 / 合伙 / LLC / fiduciary 等的非公司经营；雇员提供的服务豁免。
- Banking corporation tax（BCT 另指银行公司税，注意缩写歧义）。
- NYC PTET（见 `business-tax.md`）。
- 分摊 / 客户来源地（receipts factor、customer sourcing）与州层不同。

### NYC 个人所得税
- NYC resident / nonresident 地方所得税（DTF 表单入口：`tax.ny.gov/pit/file/nyc_yonkers_residents.htm`）。
- NYC 个人抵免（NYC EIC、household、child/dependent care，见 `credits-incentives.md`）。

### NYC 消费税与转让税（NYC DOF）
- Hotel room occupancy tax、commercial rent tax（CRT）、commercial motor vehicle tax（CMVT）、cigarette and other tobacco products tax、horse race admission tax、retail beer/wine/liquor license tax、taxicab license transfer tax、utility tax、E-911 surcharge、annual report of fire premiums tax。
- NYC RPTT（Real Property Transfer Tax）、NYC mortgage recording tax（见 `real-estate-transfer.md`）。
- 地方销售税附加与 sourcing（见 `sales-use-tax.md`）。

### NYC 许可与合规
- DCWP 一般商业执照；Buildings（分区 / CO / 标牌）；Fire；Health（食品）；BIC（特定行业）；TLC。
- 房产税分类评估与 STAR 地方衔接（见 `property-tax.md`）。

### Yonkers
- 地方个人所得税（residents / nonresidents）；地方规则须在 `yonkersny.gov` 核实。
- 不得把 NYC 地方税自动套到 Yonkers（两套独立地方规则）。

## 常见表格（编号须在回答时打开官方页面核实）
- NYC GCT：NYC-3L / NYC-3A / NYC-4S / NYC-245 / NYC-EXT 等（本次检索见于 NYC DOF 官方页，税年版本须核实）。
- NYC BCT / UBT：NYC-202 / NYC-204 等（本次检索见于官方页）。
- NYC 企业税总入口与申报：https://www.nyc.gov/site/finance/business/business.page
- NYC filing information：https://nyc.gov/site/finance/business/business-filing-information.page

## 官方入口
- NYC 企业税与消费税：https://www.nyc.gov/site/finance/business/business.page
- NYC filing information：https://nyc.gov/site/finance/business/business-filing-information.page
- DTF NYC / Yonkers residents：https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm
- NYC 政府总入口：https://www.nyc.gov/
- Yonkers：https://www.yonkersny.gov/

## 已验证的二级页面链接（本次实际打开，首页链接不算；见 inventory-log）
| 页面 | URL | 用途 |
|---|---|---|
| NYC Business & excise taxes | https://www.nyc.gov/site/finance/business/business.page | BCT / GCT / UBT / RPTT / MRT / hotel / utility 等税名 |
| NYC Business Filing Information | https://www.nyc.gov/site/finance/business/business-filing-information.page | GCT/UBT 申报、替代分摊、罚款 |
| NYC GCT | https://nyc.gov/site/finance/business/business-general-corporation-tax-gct.page | S corp 与 NYC 不承认州 S 选择的表述 |
| NYC UBT | https://nyc.gov/site/finance/business/business-unincorporated-business-tax-ubt.page | UBT 表格与 credits |
| DTF NYC / Yonkers | https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm | 州层对地方个人所得税的规定 |

## 已知易错点（Known pitfalls）
1. 把 NYC 的 GCT / BCT / UBT 当成纽约州公司税，或反之。
2. 把 NYC 个人所得税附加当成州个人所得税的一部分。
3. 以为 Yonkers 与 NYC 地方税相同（各自独立）。
4. 把 NYC GCT 的 S corp 处理与州 S 选择混为一谈。
5. 忽略 NYC 消费税（hotel occupancy、CRT 等）仅在 NYC 适用。
6. 引用旧税年的 NYC 表格编号（NYC DOF 页面含税年标签）。
7. 把 NYC DOF 上诉（Tax Appeals Tribunal）与 DTF 异议路径混淆。
8. 忽略 NYC 地方许可机关（DCWP / Buildings / BIC）与州许可并行。

## 检索关键词建议
- "NYC general corporation tax GCT unincorporated business tax UBT business corporation tax BCT"
- "NYC resident nonresident income tax Yonkers"
- "NYC hotel occupancy tax commercial rent tax CRT DOF"

## 建议交叉核对的第二来源类型（Recommended second source）
- 地方企业所得税：NYC DOF 官方页（L2）+ NYC Administrative Code（L1）+ DTF 对应说明（州层交叉）。
- 地方个人所得税：DTF NYC/Yonkers 页 + NYC DOF 页（两官方来源）。
- 地方许可：NYC 各机关官网 + NY Business Express。
