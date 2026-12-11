# IL Profile — 伊利诺伊州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: IL
state_name: Illinois
local_layer_type: local-surcharge-only
state_specific_laws: []            # Illinois无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明
- local_layer_type: local-surcharge-only：伊州**无 NYC 式城市个人所得税层**；地方层只有县房产税、home-rule 地方销售税（如芝加哥/库克县）与地方执照。故地方层文件为 local-overview.md。
- 伊州有州个人所得税（flat rate，按税年现查）；有州遗产税（Illinois estate tax）；有州房地产转让税（Real Estate Transfer Tax）。这与 TX/FL/WA 的“无州个税”不同。
- 关键机关：税务=Illinois Department of Revenue（IDOR，tax.illinois.gov）；实体=Illinois Secretary of State / Business Services（ilsos.gov）；失业=Illinois Department of Employment Security（IDES）。
- 芝加哥与库克县有 home-rule 地方税（如 Chicago real property transfer tax、地方 retailers' occupation tax），须按地点与税年现查，勿与州层混同。
- state_specific_laws: []：LLCTA 是纽约州法，伊州无对应；联邦 BOI 属联邦层。isolation_terms 已把 NY 专属词列入——IL 回答若出现这些词即 FAIL。
- il/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除，不作来源。
