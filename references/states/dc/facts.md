---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 哥伦比亚特区（DC）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：DC 是州地合一的单一政府，个人所得税由 OTR 一级征管，无下属县/市的第二层地方所得税；居民按 D-40 申报，非居民按 D-40B 申请退税。 | https://otr.cfo.dc.gov/book/individual-income-tax-filing | A | 2026-12-15 | 2027-06-15 |
| A2 | 销售与使用税：DC 有销售与使用税（含对州外购物的 use tax，可报 FR-329）；地方层不另设市/县销售税（州地合一）。 | https://otr.cfo.dc.gov/page/sales-and-use-tax | A | 2026-12-15 | 2027-06-15 |
| A3 | 企业层税与注册：DC 企业层有公司所得税与 unincorporated business tax；因州地合一，不存在县/市级企业税叠加。 | https://otr.cfo.dc.gov/page/business-tax | A | 2026-12-15 | 2027-06-15 |
| A4 | 实体注册与年度义务：实体注册与执照归 DLCP（Basic Business License），税务归 OTR，两条线分开。 | https://dlcp.dc.gov | C | 2026-12-15 | 2027-06-15 |
| A5 | 预扣与劳动税：有预扣税，由 OTR 征管；UI 归 DC Department of Employment Services（DOES）。 | https://otr.cfo.dc.gov/page/employer-withholding | A | 2026-12-15 | 2027-06-15 |
| D1 | DC 个税具体税率表与标准扣除额（按年度 tax book 现查） | — | D | 2026-12-15 | 2027-06-15 |
| D2 | unincorporated business tax 的适用门槛 | — | D | 2026-12-15 | 2027-06-15 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
