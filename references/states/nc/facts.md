---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 北卡罗来纳州（NC）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：NCDOR 税种导航列有个税（Individual Income Tax）与预扣税；税率结构与数值按 NCDOR 现查，本包不给数值。 | https://www.ncdor.gov/taxes-forms/individual-income-tax | C | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：NCDOR 设有 Sales and Use Tax 专章（E-500 申报）；除州税外，县政府可征地方销售与使用税；官方公告显示已有县加征（具体县名、生效日与幅度见 `facts.md` B1）。 | https://www.ncdor.gov/taxes-forms/sales-and-use-tax | C | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：企业层同时有企业所得税与**特许经营税（franchise）**，另有 Privilege License Tax；三者不是一回事，不得混称。 | https://www.ncdor.gov/taxes-forms/individual-income-tax | C | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿；税号与预扣账户归 NCDOR，两条线分开办。 [首页来源，待核正文]| https://www.ncdor.gov | C | 2026-12-11 | 2027-06-11 |
| A5 | 预扣与劳动税：有州预扣税（Withholding Tax），按 NCDOR 预扣专章办理；UI 由州就业安全部门管理，入口以官方现查。 | https://www.ncdor.gov/taxes-forms/individual-income-tax | C | 2026-12-11 | 2027-06-11 |
| B1 | Mecklenburg 县地方销售与使用税加征（原断言含具体起征日与 1%，本轮未取得官方公告正文；**旧来源是 individual-income-tax 页，主题不符**） | https://www.ncdor.gov/local-government | D | 2026-12-15 | 2027-06-11 |
| D1 | NC 是否有地方所得税（本包按“无”使用，须核 NCDOR） | — | D | 2026-12-11 | 2027-06-11 |
| D2 | NC 个税税率结构（单一/分级）与现行税率 | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
