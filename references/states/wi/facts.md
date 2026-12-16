---
last_verified: "2026-12-16"
review_by: "2027-07-16"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 威斯康星州（WI）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：WI 征州个人所得税；与 IL/IN/KY/MI 有工资类报酬互惠（见 interstate/data/reciprocity.yaml），其他州来源所得另有抵免机制；跨州见 interstate 层。 | https://www.revenue.wi.gov/Pages/FAQS/pcs-work.aspx | C | 2026-12-16 | 2027-07-16 |
| A2 | 销售与使用税：WI 征州销售与使用税，部分县另征县销售税；远程卖家与 marketplace provider 规则按官方现查，地方组件须按具体地址核。 | https://revenue.wi.gov/Pages/FAQS/pcs-topics.aspx | C | 2026-12-16 | 2027-07-16 |
| A3 | 企业层税与注册：WI 企业层有 corporation franchise or income tax；收入、销售与预扣均归 DOR 的 Income, Sales and Excise Tax 部门，实体注册另归 DFI。 | https://www.revenue.wi.gov/Pages/Contact/ise.aspx | C | 2026-12-16 | 2027-07-16 |
| A4 | 实体注册与年度义务：实体设立与年报归 DFI；税务登记、销售税许可与预扣账户归 DOR，两条线分开。 | https://www.wdfi.org | C | 2026-12-16 | 2027-07-16 |
| A5 | 预扣与劳动税：WI 雇员预扣归 DOR，失业保险归 Department of Workforce Development；关闭企业须分别关闭 withholding、sales/use 与 income/franchise 账户。 | https://revenue.wi.gov/Pages/FAQS/ise-closebus.aspx | C | 2026-12-16 | 2027-07-16 |
| B1-1 | WI 工资类报酬互惠州（IL / IN / KY / MI；仅限雇员所得，不含财产出售、租金、彩票等） | https://www.revenue.wi.gov/Pages/FAQS/pcs-work.aspx | C | 2026-12-16 | 2027-07-16 |
| B1-2 | WI 远程卖家经济联结口径（官方页说明，历史门槛数值已随立法调整）（按 revenue.wi.gov 远程卖家专章现查，不沿用旧门槛） | https://revenue.wi.gov/Pages/FAQS/pcs-topics.aspx | C | 2026-12-16 | 2027-07-16 |
| D1 | WI DOR 全部核心页 WebFetch 直连失败，正文均来自搜索引擎缓存，须现场复核 | — | D | 2026-12-16 | 2027-07-16 |
| D2 | 征县销售税的具体县清单与费率按 DOR 现查 | — | D | 2026-12-16 | 2027-07-16 |
| D3 | DFI 实体注册页与 DWD 失业保险页未取得正文 | — | D | 2026-12-16 | 2027-07-16 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
