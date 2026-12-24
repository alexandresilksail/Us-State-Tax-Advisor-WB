---
last_verified: 2026-12-09
review_by: "2027-09-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# NY Profile — 纽约州州情配置

> 本文件由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。本阶段只填试点已验证内容。

```yaml
state: NY
state_name: New York
coverage: full
pack_path: states/ny
local_layer: [city_income, local_sales, local_property]
exclusive_regimes:
  - "LLCTA"
  - "MCTMT"
  - "PTET"
  - "GCT"
  - "UBT"
  - "NYC"
  - "Yonkers"
  - "mansion tax"
  - "STAR"
  - "RPTT"
  - "convenience of the employer"
file_variants:
  local_layer: local-nyc.md            # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明

- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state NY` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- `state_specific_laws: [LLCTA]` 表示 LLCTA 是纽约州专属法；任何非 NY 州包都不得出现 LLCTA，只保留联邦 BOI（联邦层）。
- `local_layer: [city_income, local_sales, local_property]`：对应地方层文件 `local-nyc.md`（NYC / Yonkers 的城市所得税与企业税层）。
