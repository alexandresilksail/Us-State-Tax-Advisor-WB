# WA Profile — 华盛顿州州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: WA
state_name: Washington
local_layer_type: local-surcharge-only
state_specific_laws: []            # 华州无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明

- `local_layer_type: local-surcharge-only`：华州**无 NYC 式城市个人所得税层**；地方层只有县房产税、销售税地方组件、地方 B&O / 商业执照。故地方层文件为 `local-overview.md`。注意华州部分城市征 **local B&O tax**（由城市自征，DOR 不代征），这与 NYC 城市所得税不同，勿混淆。
- **华州无州个人所得税**，但有 **B&O tax（总收入税，50+ 分类）** 与 **capital gains tax（资本利得税）**；还有 **WA Cares / Paid Leave** 雇员预扣项目。这四点并存是华州核心州情，回答须区分层级与税种。
- **华州有独立州遗产税（estate tax）**——与 TX/FL/CA 的"无州遗产税"不同，这是跨州隔离的关键差异点。
- **无人认领财产（UCP）由 DOR 保管**（非 State Treasurer）。
- `state_specific_laws: []`：LLCTA 是纽约州法，华州无对应；华州包只保留联邦 BOI（联邦层）。`isolation_terms` 已把 LLCTA 列入——WA 回答若出现 LLCTA 即 FAIL。
- `wa/inventory-log.md` 记录本次实际打开的官方页面与失败页，失败页严禁作来源。
