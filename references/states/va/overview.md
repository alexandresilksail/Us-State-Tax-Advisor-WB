---
last_verified: "2026-12-16"
review_by: "2027-06-20"
watch: "三层框架、机关名称与税种归属是否变动"
---
# 弗吉尼亚州（VA）州情总览

## 三层框架（联邦 / 州 / 地方）

| 层级 | 本州情况 |
|---|---|
| 联邦 | IRS 所得税、FinCEN 披露、DOL 劳动规则；不因州而异 |
| 州 | 有州个人所得税；有州销售税；机关为 Virginia Department of Taxation |
| 地方 | 地方销售与使用税（州以下层级另行加征）；地方房产税（县/市评估与征收）；地方职业/营业执照税 |

## 本州要点（回答前须核）

- VA 征州个人所得税；与 PA 有工资类报酬互惠（见 interstate/data/reciprocity.yaml），他州来源所得另有抵免机制；跨州见 interstate 层。
- VA 征州销售与使用税，地方可加征销售税附加；具体税率按 locality code 查询工具现查，远程卖家与市场促进者规则另查官方专章。
- VA 企业层有公司所得税、银行特许经营税与穿透实体税；实体注册在 SCC，税务登记在 Department of Taxation。
- 实体设立与年报归 State Corporation Commission；税务登记与 eForms/eServices 归 Department of Taxation。
- VA 雇员在州内工作即触发预扣登记；VA-6 与 W-2/1099 须按官方指南申报；失业保险归 VEC，税务与 VEC 账户自 2026-08-01 起不再互联。

## 官方入口

| 页面 | URL |
|---|---|
| Virginia Department of Taxation | https://tax.virginia.gov |
| Virginia State Corporation Commission | https://www.scc.virginia.gov |

## 已知易错点

1. 把州销售税率当客户适用税率（地方附加须按 locality 另查）
2. 把 BPOL 地方营业执照税当成州层税种
3. 忽略 VA 与 VEC 账户解耦后的双线登记

## 建议交叉核对的第二来源

- 税务机关的税种清单页 + 该税种专章页互证（避免只引首页）
- 涉及联邦层时与 `references/federal/agencies.md` 的官方入口互证
- 涉及跨州时与 `references/interstate/` 对应文件互证，并分别核两州官方来源

## 检索关键词建议

- Virginia individual income tax reciprocity Pennsylvania
- Virginia sales tax locality code lookup
- Virginia employer withholding VA-6
