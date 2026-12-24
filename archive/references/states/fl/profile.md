---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# FL Profile — 佛罗里达州州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: FL
state_name: Florida
coverage: full
pack_path: states/fl
local_layer: [local_sales, local_property]
exclusive_regimes:
  - "reemployment tax"
  - "documentary stamp tax"
  - "discretionary sales surtax"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明

- `local_layer: [local_sales, local_property]`：佛州**无城市所得税层**；地方层为县 discretionary sales surtax、tourist development tax、县房产税（property appraiser / tax collector）、地方商业执照。故地方层文件为 `local-overview.md`。
- **佛州无州个人所得税（no state individual income tax）**是本州最核心州情；但对企业所得征 corporate income tax（也称 franchise tax）。回答中若出现州级 individual income tax 须视为红旗。
- **佛州独特机关设置**：reemployment tax（失业税）由 Department of Revenue 征收，而非独立劳工厅；新雇员报告亦归 DOR，失业保险申领归 Department of Commerce。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state FL` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- `fl/inventory-log.md` 记录本次实际打开的官方页面与失败页，失败页严禁作来源。
