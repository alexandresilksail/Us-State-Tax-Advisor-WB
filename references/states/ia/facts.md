---
last_verified: "2026-12-11"
review_by: "2027-06-11"
watch: "断言是否仍成立；B 类数值是否需按税年刷新"
---
# 艾奥瓦州（IA）断言清单

> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / **C** 二手来源 / **D** 待核实。D 类不得作为结论输出。

| ID | 断言 | 来源 | tier | 核验日 | 复核 |
|---|---|---|---|---|---|
| A3 | 企业层税与注册：Iowa 设公司所得税（corporate income tax），并对外州_pass-through_实体非居民合伙人要求 composite return（2022 起）。**旧版"无 state franchise tax"为否定性存在断言、无官方税种清单支撑，已撤下并降入 D3** | https://revenue.iowa.gov/taxes/tax-guidance/withholding-tax/iowa-withholding-tax-information | B | 2026-12-15 | 2027-06-11 |


## 使用规则

1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。
2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。
3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。
