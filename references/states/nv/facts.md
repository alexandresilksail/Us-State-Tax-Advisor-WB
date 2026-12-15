---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 内华达州（NV）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A1 | 个税：官方 Tax Types 清单逐一枚举 DOR 征管的税种，其中**没有个人所得税**（有 Commerce Tax、Modified Business Tax、销售税、房产税等）。据此判断 NV 不征州个人所得税。 | https://tax.nv.gov/tax-types/ | C | 2026-12-11 | 2027-06-11 |
| A2 | 销售与使用税：州销售与使用税之外，地方层有销售税组件；地方财政与销售税由 DOR 的地方政府条线管理。 | https://tax.nv.gov/tax-types/sales-tax-use-tax/ | C | 2026-12-11 | 2027-06-11 |
| A3 | 企业层税与注册：无州个税不代表无企业税负：**Commerce Tax** 按行业总收入、**Modified Business Tax** 按工资单计征，两者基数不同。 | https://tax.nv.gov/tax-types/commerce-tax/ | C | 2026-12-11 | 2027-06-11 |
| A4 | 实体注册与年度义务：实体设立与年报归州务卿（域名已实测可达）；营业执照（state business license）与新州的税务登记归 DOR。 [首页来源，待核正文]| https://www.nvsos.gov | C | 2026-12-11 | 2027-06-11 |
| A5 | 预扣与劳动税：无州个税预扣；但雇主仍可能因 **Modified Business Tax**（按工资）产生申报义务。 | https://tax.nv.gov/tax-types/modified-business-tax/ | C | 2026-12-11 | 2027-06-11 |
| D1 | NV 地方销售税的具体层级与最高组合率 | — | D | 2026-12-11 | 2027-06-11 |
| D2 | NV 州营业执照与 DOR 登记的先后顺序（以官方现查） | — | D | 2026-12-11 | 2027-06-11 |

## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
