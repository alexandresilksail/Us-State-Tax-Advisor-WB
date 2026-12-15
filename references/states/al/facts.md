---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 阿拉巴马州（AL）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：ADOR 的 Individual & Corporate 处同时管个税、公司税、合伙/S 公司、fiduciary 与预扣。 | https://www.revenue.alabama.gov/individual-corporate/ | C | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：州销售与使用税 + 县/市地方销售税。官方提供 ONE SPOT：把州与地方销售税、使用税、租赁税、住宿税统一电子申报与缴纳。 | https://www.revenue.alabama.gov/division/sales-use/ | C | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：实体层除公司所得税外，还有 **Business Privilege Tax**（按净值等基数）与金融机构消费税；与销售税、预扣税分属不同申报。 | https://www.revenue.alabama.gov/individual-corporate/ | C | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿；税务账户（含 ONE SPOT）归 ADOR。**SOS 页本轮仅确认域名可达、未取得正文，标待核实** | https://www.sos.alabama.gov | C | 2026-12-15 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（withholding），由 ADOR 的 Individual & Corporate 处管理；UI 归州劳动部门，入口以官方现查。 | https://www.revenue.alabama.gov/individual-corporate/ | C | 2026-12-15 | 2027-06-11 |
| D1 | AL 是否有地方所得税（**不得按"无"使用**） | 缺官方税种清单：本轮未取得 AL 地方所得税存废的官方明示页 | D | 2026-12-15 | 2027-06-11 |
| D2 | AL 个税与公司税税率结构 | — | D | 2026-12-11 | 2027-06-11 |

| D3 | 是否存在州级 franchise tax（否定性存在断言） | 缺官方税种清单：本轮未取得明示存废页；不得写成"无"，只能标待核实 | D | 2026-12-15 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
