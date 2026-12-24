---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# IL Profile — 伊利诺伊州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: IL
state_name: Illinois
coverage: full
pack_path: states/il
local_layer: [local_sales, local_property, local_transfer]
exclusive_regimes:
  - "Personal Property Replacement Tax"
  - "home rule"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明
- `local_layer: [local_sales, local_property, local_transfer]`：伊州**无城市所得税层**；地方层为县房产税、home-rule 地方销售税（如芝加哥 / 库克县）、地方转让税与地方执照。故地方层文件为 `local-overview.md`。
- 伊州有州个人所得税（flat rate，按税年现查）；有州遗产税（Illinois estate tax）；有州房地产转让税（Real Estate Transfer Tax）。这与 TX/FL/WA 的“无州个税”不同。
- 关键机关：税务=Illinois Department of Revenue（IDOR，tax.illinois.gov）；实体=Illinois Secretary of State / Business Services（ilsos.gov）；失业=Illinois Department of Employment Security（IDES）。
- 芝加哥与库克县有 home-rule 地方税（如 Chicago real property transfer tax、地方 retailers' occupation tax），须按地点与税年现查，勿与州层混同。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state IL` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- il/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除，不作来源。
