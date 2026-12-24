---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "待核实断言是否已在官方页面上确认、官方口径冲突是否已解决"
---

# CA Verification Notes — 加州特有易错点与复核策略

## 概述
加州来源获取特点与跨州隔离要点。供回答前 red-team pass 使用。

## 负责机关
全机关。

## 关键概念（回答时逐项核实）
- CDTFA / EDD 直接 WebFetch 有 CloudFront 拦截 → 优先 WebSearch 命中官方 PDF/深链
- DCC 页面受限 → 大麻许可主题标导航级/待核实
- 地方层只有销售税附加区/房产税/执照，无 NYC 式城市所得税
- LLCTA 是纽约州法，加州包绝不出现；联邦 BOI 属联邦层
- 税率/门槛/截止日/表格号一律按税年现查官方，不写死

## 官方入口（已验证深链）
| 页面 | URL |
|---|---|
| CDTFA | https://cdtfa.ca.gov/taxes-and-fees/sutprograms.htm |
| EDD DE44 | https://edd.ca.gov/pdf_pub_ctr/DE44.pdf |

## 已知易错点（Known pitfalls）
1. 禁止把纽约规则/术语迁移到加州
2. 失败页（404/403）严禁作来源
3. 不得凭记忆填数字

## 建议交叉核对的第二来源（Recommended second source）
- 每结论至少 A/B/C/D 分层标注
- 官方单源时用第二路径复算或换官方页验证

## 检索关键词建议
- California source verification
- cross-state isolation NY CA
- CDTFA EDD access
