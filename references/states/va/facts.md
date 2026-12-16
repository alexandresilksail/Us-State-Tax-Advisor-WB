---
last_verified: "2026-12-16"
review_by: "2027-06-20"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 弗吉尼亚州（VA）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：VA 征州个人所得税；与 PA 有工资类报酬互惠（见 interstate/data/reciprocity.yaml），他州来源所得另有抵免机制；跨州见 interstate 层。 | https://www.tax.virginia.gov/forms/?search=763&year=All&category=1&page=1 | C | 2026-12-16 | 2027-06-20 |
| A2 | 销售与使用税：VA 征州销售与使用税，地方可加征销售税附加；具体税率按 locality code 查询工具现查，远程卖家与市场促进者规则另查官方专章。 | https://www.tax.virginia.gov/eforms | C | 2026-12-16 | 2027-06-20 |
| A3 | 企业层税与注册：VA 企业层有公司所得税、银行特许经营税与穿透实体税；实体注册在 SCC，税务登记在 Department of Taxation。 | https://www.tax.virginia.gov/eforms | C | 2026-12-16 | 2027-06-20 |
| A4 | 实体注册与年度义务：实体设立与年报归 State Corporation Commission；税务登记与 eForms/eServices 归 Department of Taxation。 | https://www.scc.virginia.gov | C | 2026-12-16 | 2027-06-20 |
| A5 | 预扣与劳动税：VA 雇员在州内工作即触发预扣登记；VA-6 与 W-2/1099 须按官方指南申报；失业保险归 VEC，税务与 VEC 账户自 2026-08-01 起不再互联。 | https://prd-tax.virginiainteractive.org/sites/default/files/vatax-pdf/employer-withholding-instructions.pdf | C | 2026-12-16 | 2027-06-20 |
| B1-1 | VA 雇主年度预扣汇总与工资报表截止时点（VA-6 / VA-6H 连同 W-2 / 1099 于次年 1 月 31 日到期） | https://prd-tax.virginiainteractive.org/sites/default/files/vatax-pdf/employer-withholding-instructions.pdf | C | 2026-12-16 | 2027-06-20 |
| D1 | VA 核心页 WebFetch 直连失败，正文来自缓存，须现场复核 | — | D | 2026-12-16 | 2027-06-20 |
| D2 | 个税税率表与标准扣除按官方 tax book 现查，本包不给数值 | — | D | 2026-12-16 | 2027-06-20 |
| D3 | SCC 注册页与地方 BPOL 清单未取得正文 | — | D | 2026-12-16 | 2027-06-20 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
