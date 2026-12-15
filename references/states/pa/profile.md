---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# PA Profile — 宾夕法尼亚州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: PA
state_name: Pennsylvania
coverage: full
pack_path: states/pa
local_layer: [city_income, occupational_license, local_sales, local_property, local_transfer]
exclusive_regimes:
  - "Act 32"
  - "CNIT"
  - "BIRT"
  - "Net Profits Tax"
  - "Local Services Tax"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明
- `local_layer: [city_income, occupational_license, local_sales, local_property, local_transfer]`：宾州地方层分两类体系：**Act 32 local earned income tax（市/镇/学区征收、雇主代扣、由税务征收委员会集中管理）**，与**费城独立地方税体系**（Wage/Earnings Tax、Net Profits Tax、BIRT、Realty Transfer Tax、Local Services Tax；费城**不在 Act 32 体系内**）；Philadelphia 与 Allegheny County 另有地方销售税（按官方现查）。故地方层文件为 `local-overview.md`，须完整说明费城独立体系。
- 宾州核心州情：**有州个人所得税（flat，按税年现查）**；**有 Inheritance and Estate Tax（继承/遗产税，按受益人与死者关系）**；**有 Realty Transfer Tax（按官方现查）**；**有 Corporate Net Income Tax（CNIT，税率按递减表，按税年现查）**；地方 earned income tax 由地方征收（Act 32）；费城另有独立地方税体系。
- 关键机关：税务=Pennsylvania Department of Revenue（PA.gov/agencies/revenue，myPATH 申报）；实体=Department of State / Bureau of Corporations and Charitable Organizations（BCCO）；失业/工伤=L&I（Department of Labor and Industry）；若干许可由专门 boards。
- 宾州 CNIT 有立法递减表，且 Act 45 of 2025 就 R&E、QPP、利息费用与联邦脱钩——按官方现查，禁止记忆单一税率。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state PA` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- pa/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除。
