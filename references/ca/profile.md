# CA Profile — 加利福尼亚州州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自加州试点实测，未臆造。

```yaml
state: CA
state_name: California
local_layer_type: local-surcharge-only
state_specific_laws: []            # 加州无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明

- `local_layer_type: local-surcharge-only`：加州主要城市（LA / SF / San Diego）**无 NYC 式城市个人所得税 / 企业税层**；地方层只有销售税附加区（district tax）、房产税（县 assessor）、地方商业执照。故地方层文件为 `local-overview.md`，不得罗列城市税种。
- `state_specific_laws: []`：LLCTA 是纽约州法，加州无对应；加州包只保留联邦 BOI（联邦层）。`isolation_terms` 已把 LLCTA 列入——CA 回答若出现 LLCTA 即 FAIL。
- `isolation_terms` 含纽约专属词（供其它州回答的隔离检查）；`ca/inventory-log.md` 记录本次实际打开的官方页面与失败页，失败页严禁作来源。
