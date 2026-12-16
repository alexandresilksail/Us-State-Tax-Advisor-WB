---
last_verified: "2026-12-16"
review_by: "2027-07-16"
watch: "三层框架、机关名称与税种归属是否变动"
---
# 威斯康星州（WI）州情总览

## 三层框架（联邦 / 州 / 地方）

| 层级 | 本州情况 |
|---|---|
| 联邦 | IRS 所得税、FinCEN 披露、DOL 劳动规则；不因州而异 |
| 州 | 有州个人所得税；有州销售税；机关为 Wisconsin Department of Revenue |
| 地方 | 地方销售与使用税（州以下层级另行加征）；地方房产税（县/市评估与征收） |

## 本州要点（回答前须核）

- WI 征州个人所得税；与 IL/IN/KY/MI 有工资类报酬互惠（见 interstate/data/reciprocity.yaml），其他州来源所得另有抵免机制；跨州见 interstate 层。
- WI 征州销售与使用税，部分县另征县销售税；远程卖家与 marketplace provider 规则按官方现查，地方组件须按具体地址核。
- WI 企业层有 corporation franchise or income tax；收入、销售与预扣均归 DOR 的 Income, Sales and Excise Tax 部门，实体注册另归 DFI。
- 实体设立与年报归 DFI；税务登记、销售税许可与预扣账户归 DOR，两条线分开。
- WI 雇员预扣归 DOR，失业保险归 Department of Workforce Development；关闭企业须分别关闭 withholding、sales/use 与 income/franchise 账户。

## 官方入口

| 页面 | URL |
|---|---|
| Wisconsin Department of Revenue | https://www.revenue.wi.gov |
| Wisconsin Department of Financial Institutions | https://www.wdfi.org |

## 已知易错点

1. 把互惠当成覆盖所有所得类型（WI 官方明示仅限雇员工资类报酬）
2. 把州销售税率当作客户适用税率（县组件须叠加）
3. 漏掉关停企业时的多账户分别注销

## 建议交叉核对的第二来源

- 税务机关的税种清单页 + 该税种专章页互证（避免只引首页）
- 涉及联邦层时与 `references/federal/agencies.md` 的官方入口互证
- 涉及跨州时与 `references/interstate/` 对应文件互证，并分别核两州官方来源

## 检索关键词建议

- Wisconsin reciprocity Illinois Indiana Kentucky Michigan
- Wisconsin county sales tax
- Wisconsin corporation franchise tax
