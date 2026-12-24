---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# CA Profile — 加利福尼亚州州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自加州试点实测，未臆造。

```yaml
state: CA
state_name: California
coverage: full
pack_path: states/ca
local_layer: [local_sales, local_property, local_transfer]
exclusive_regimes:
  - "district tax"
  - "documentary transfer tax"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明

- `local_layer: [local_sales, local_property, local_transfer]`：加州**无城市所得税层**；地方层为销售税附加区（district tax）、房产税（县 assessor）、地方商业执照与地方转让税。故地方层文件为 `local-overview.md`，不得罗列其他辖区的税种。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state CA` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
