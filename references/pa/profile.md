# PA Profile — 宾夕法尼亚州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: PA
state_name: Pennsylvania
local_layer_type: local-surcharge-only
state_specific_laws: []            # Pennsylvania无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明
- local_layer_type: local-surcharge-only：宾州**无 NYC 式城市个人所得税层**；但地方层较复杂——有 **local earned income tax（地方 earned income 税，由市/镇/学区征收，via Act 32）**，费城（Philadelphia）与 Allegheny County 另有地方销售税（Philly 2% / Allegheny 1%，按官方现查）。故地方层文件为 local-overview.md，须说明这些地方层但不得罗列 NYC 税种。
- 宾州核心州情：**有州个人所得税（flat 3.07%，按税年现查）**；**有 Inheritance and Estate Tax（继承/遗产税，按受益人与死者关系）**；**有 Realty Transfer Tax（1%，按官方现查）**；**有 Corporate Net Income Tax（CNIT，税率按 2023 起递减表，按税年现查）**；地方 earned income tax 由地方征收（Act 32）。
- 关键机关：税务=Pennsylvania Department of Revenue（PA.gov/agencies/revenue，myPATH 申报）；实体=Department of State / Bureau of Corporations and Charitable Organizations（BCCO）；失业/工伤=L&I（Department of Labor and Industry）；若干许可由专门 boards。
- 宾州 CNIT 有立法递减表（2023 起逐年降至 2031 的 4.99%），且 Act 45 of 2025 就 R&E、QPP、利息费用与联邦脱钩——按官方现查，禁止记忆单一税率。
- state_specific_laws: []：LLCTA 是纽约州法，宾州无对应；联邦 BOI 属联邦层。isolation_terms 已把 NY 专属词列入——PA 回答若出现这些词即 FAIL。注意 PA 与 NJ 有 reciprocal agreement，属跨州事实，须指向官方。
- pa/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除。
