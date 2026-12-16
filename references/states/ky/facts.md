---
last_verified: "2026-12-16"
review_by: "2027-08-16"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 肯塔基州（KY）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：KY 征州个人所得税，税率按税年与最新立法现查（见 facts B1-1）；非居民与部分年度居民另用专门表格。 | https://revenue.ky.gov/Forms/INSTR-41APTE(I)%20(2025).pdf | C | 2026-12-16 | 2027-08-16 |
| A2 | 销售与使用税：KY 征州销售与使用税，并为 SST full 成员；使用税抵免仅限他州州级销售税，市/县/外国销售税不可抵免（见 facts B1-2）。 | https://revenue.ky.gov/Business/Sales-Use-Tax/pages/default.aspx | C | 2026-12-16 | 2027-08-16 |
| A3 | 企业层税与注册：KY 企业层有公司所得税与 LLET；穿透实体须按官方说明申报相应表格，实体注册在 Secretary of State。 | https://revenue.ky.gov/Forms/INSTR-41APTE(I)%20(2025).pdf | C | 2026-12-16 | 2027-08-16 |
| A4 | 实体注册与年度义务：实体设立与年报归 Secretary of State；税务登记、MyTaxes 账户与各项申报归 Department of Revenue。 | https://www.sos.ky.gov | C | 2026-12-16 | 2027-08-16 |
| A5 | 预扣与劳动税：KY 雇主预扣经 MyTaxes 办理，预扣与销售/使用税各有单独申报频率；具体截止日按 DOR 税务日历现查。 | https://revenue.ky.gov/Documents/4-10-25%20Reminder%20Withholding%20and%20Sales%20%26%20Use%20Tax%20April%20Due%20Dates.pdf | C | 2026-12-16 | 2027-08-16 |
| B1-1 | KY 个人所得税一般税率（2026 税年起）（3.5%（HB 1 自 2026-01-01 起适用）） | https://revenue.ky.gov/Forms/INSTR-41APTE(I)%20(2025).pdf | C | 2026-12-16 | 2027-08-16 |
| B1-2 | KY 使用税税率与抵免边界（6%；抵免仅限他州州级销售税，市/县/外国销售税不可抵） | https://revenue.ky.gov/Forms/740-NP%20Packet%20Instructions%20(2025).pdf | C | 2026-12-16 | 2027-08-16 |
| D1 | KY DOR 页面 WebFetch 直连失败，正文来自缓存，须现场复核 | — | D | 2026-12-16 | 2027-08-16 |
| D2 | LLET 税基、门槛与废止状态本包不作结论 | — | D | 2026-12-16 | 2027-08-16 |
| D3 | 地方 occupational license fee 的具体市镇清单未取得官方清单 | — | D | 2026-12-16 | 2027-08-16 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
