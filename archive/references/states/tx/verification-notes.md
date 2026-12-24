---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "待核实断言是否已在官方页面上确认、官方口径冲突是否已解决"
---

# TX Verification Notes — 德州特有易错点与复核策略

## 概述
德州来源获取特点与跨州隔离要点。供回答前 red-team pass 使用。

## 负责机关
全机关。

## 关键概念（回答时逐项核实）
- 德州无州个人所得税是最核心州情，任何出现 individual income tax 的回答须警惕
- Franchise tax 基于 margin，不是 corporate income tax
- 销售税地方组件由 Comptroller 代征，勿套纽约地方机关
- LLCTA 是纽约州法，德州包绝不出现；联邦 BOI 属联邦层
- 税率/门槛/截止日/表格号一律按税年现查官方，不写死

## 官方入口（已验证深链）
| 页面 | URL |
|---|---|
| Texas Taxes (Comptroller) | https://comptroller.texas.gov/taxes/ |
| SOS Business in Texas | https://sos.texas.gov/business |

## 已知易错点（Known pitfalls）
1. 禁止把纽约规则/术语迁移到德州
2. 失败页（404/403）严禁作来源
3. 不得凭记忆填数字

## 建议交叉核对的第二来源（Recommended second source）
- 每结论至少 A/B/C/D 分层标注
- 官方单源时用第二路径复算或换官方页验证

## 检索关键词建议
- Texas source verification
- cross-state isolation NY TX
- no state income tax verify
