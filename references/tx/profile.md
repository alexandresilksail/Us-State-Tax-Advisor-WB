# TX Profile — 德克萨斯州州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: TX
state_name: Texas
local_layer_type: local-surcharge-only
state_specific_laws: []            # 德州无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明

- `local_layer_type: local-surcharge-only`：德州**无 NYC 式城市个人所得税 / 企业税层**；地方层只有销售税附加（city / county / special district，由 Comptroller 代征）、县房产税（appraisal district）、地方商业执照。故地方层文件为 `local-overview.md`，不得罗列城市所得税种。
- **德州无州个人所得税（no state individual income tax）**是本州最核心州情；州收入主要来自销售使用税与 franchise tax（基于 margin，非净利润）。回答中若出现州级 individual income tax 须视为红旗。
- `state_specific_laws: []`：LLCTA 是纽约州法，德州无对应；德州包只保留联邦 BOI（联邦层）。`isolation_terms` 已把 LLCTA 列入——TX 回答若出现 LLCTA 即 FAIL。
- `tx/inventory-log.md` 记录本次实际打开的官方页面与失败页，失败页严禁作来源。
