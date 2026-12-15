---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "待核实断言是否已在官方页面上确认、官方口径冲突是否已解决"
---

# IL Verification Notes — 伊州易错点与复核策略

## 概述
汇总伊州特有易错点、第二来源类型与跨州隔离策略。供回答前 red-team pass 使用。

## 负责机关
全机关（IDOR / SOS / IDES / 地方）。

## 关键概念（回答时逐项核实）
- 伊州有州个税与州遗产税——不可声称无州个税/无遗产税
- UI 归 IDES、预扣归 IDOR——机关分立
- 芝加哥/库克县 home-rule 地方税按地点现查
- 税率/门槛/日期/表格号一律现查，禁止记忆
- 联邦 BOI 标注联邦层，不与任何州法混用
- 跨州隔离：NY 专属词（NYC/MCTMT/LLCTA 等）不得出现在 IL 回答

## 官方入口（已验证深链）
| 页面 | URL |
|---|---|
| IL DOR Home | https://tax.illinois.gov/ |
| IL SOS Business Services | https://ilsos.gov/departments/business_services/home.html |
| IDES UI rates | https://ides.illinois.gov/content/dam/soi/en/web/ides/ides_forms_and_publications/EA-50_2026.pdf |

## 已知易错点（Known pitfalls）
1. 套用 TX/FL/WA 的“无州个税”到伊州
2. 把 NY 城市税/LLCTA 写进伊州回答
3. 凭记忆写任何税率
4. 忽略地方 home-rule 层

## 建议交叉核对的第二来源（Recommended second source）
- 每结论至少双官方源（ statute + agency guidance ）
- 近期 bulletin 与总入口互证

## 检索关键词建议
- Illinois tax verification
- Illinois cross state isolation
- Illinois official sources
