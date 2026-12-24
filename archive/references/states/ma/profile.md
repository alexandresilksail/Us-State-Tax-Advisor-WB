---
last_verified: 2026-12-11
review_by: "2027-09-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# MA Profile — 马萨诸塞州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: MA
state_name: Massachusetts
coverage: full
pack_path: states/ma
local_layer: [local_property]
exclusive_regimes:
  - "high-income surtax"
  - "deeds excise"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明
- `local_layer: [local_property]`：麻州**无城市所得税层**；地方层为城市/镇房产税（city/town assessor）、地方 lodging excise（room occupancy，州税 + 地方 option，费率按官方现查）与地方执照。故地方层文件为 `local-overview.md`。
- 麻州核心州情：**有州个人所得税**（基准税率 + 高收入附加税 surtax，按税年现查）；**有独立州遗产税**（estate tax，门槛按官方现查）；deeds excise（房地产转让，按售价以官方规定的固定计价单位为基数分档，费率与计价单位均按官方现查）。
- 关键机关：税务=Massachusetts Department of Revenue（DOR，mass.gov）；实体=Secretary of the Commonwealth / Corporations Division；失业=Department of Unemployment Assistance（DUA）；工伤=Department of Industrial Accidents（DIA）；家庭假=Massachusetts Paid Family and Medical Leave。
- 麻州地方层由 city/town 征收房产税，DOR Division of Local Services 提供监督与 equalization；地方另有 room occupancy excise（local option）与 meals tax（local option）。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state MA` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- ma/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除。
