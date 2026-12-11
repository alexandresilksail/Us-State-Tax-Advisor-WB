# MA Profile — 马萨诸塞州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: MA
state_name: Massachusetts
local_layer_type: local-surcharge-only
state_specific_laws: []            # Massachusetts无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明
- local_layer_type: local-surcharge-only：麻州**无 NYC 式城市个人所得税层**；地方层只有城市/镇房产税（city/town assessor）、地方 lodging excise（room occupancy，state 5.7% + local option）与地方执照。故地方层文件为 local-overview.md。
- 麻州核心州情：**有州个人所得税**（5.0% + 高收入 4% surtax，按税年现查）；**有独立州遗产税**（estate tax，2023 起门槛按官方现查）；deeds excise（房地产转让，Sales price 每 $500，按官方现查）。
- 关键机关：税务=Massachusetts Department of Revenue（DOR，mass.gov）；实体=Secretary of the Commonwealth / Corporations Division；失业=Department of Unemployment Assistance（DUA）；工伤=Department of Industrial Accidents（DIA）；家庭假=Massachusetts Paid Family and Medical Leave。
- 麻州地方层由 city/town 征收房产税，DOR Division of Local Services 提供监督与 equalization；地方另有 room occupancy excise（local option）与 meals tax（local option）。
- state_specific_laws: []：LLCTA 是纽约州法，麻州无对应；联邦 BOI 属联邦层。isolation_terms 已把 NY 专属词列入——MA 回答若出现这些词即 FAIL。
- ma/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除。
