# FL Profile — 佛罗里达州州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: FL
state_name: Florida
local_layer_type: local-surcharge-only
state_specific_laws: []            # 佛州无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明

- `local_layer_type: local-surcharge-only`：佛州**无 NYC 式城市个人所得税/企业税层**；地方层只有县 discretionary sales surtax、tourist development tax、县房产税（property appraiser / tax collector）、地方商业执照。故地方层文件为 `local-overview.md`。
- **佛州无州个人所得税（no state individual income tax）**是本州最核心州情；但对企业所得征 corporate income tax（也称 franchise tax）。回答中若出现州级 individual income tax 须视为红旗。
- **佛州独特机关设置**：reemployment tax（失业税）由 Department of Revenue 征收，而非独立劳工厅；新雇员报告亦归 DOR，失业保险申领归 Department of Commerce。
- `state_specific_laws: []`：LLCTA 是纽约州法，佛州无对应；佛州包只保留联邦 BOI（联邦层）。`isolation_terms` 已把 LLCTA 列入——FL 回答若出现 LLCTA 即 FAIL。
- `fl/inventory-log.md` 记录本次实际打开的官方页面与失败页，失败页严禁作来源。
