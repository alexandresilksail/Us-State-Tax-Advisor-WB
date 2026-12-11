# NJ Profile — 新泽西州情配置

> 由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: NJ
state_name: New Jersey
local_layer_type: local-surcharge-only
state_specific_laws: []            # New Jersey无对应 NY LLCTA 的州级受益人披露法；联邦 BOI 属联邦层，不在此列
file_variants:
  local_layer: local-overview.md   # local-surcharge-only → 不建 local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer, LLCTA, Empire State, STAR credit]
```

## 说明
- local_layer_type: local-surcharge-only：新州**无 NYC 式城市个人所得税层**；地方层只有市/县房产税与地方执照。故地方层文件为 local-overview.md。
- 新州核心州情：**有 Gross Income Tax（州个人所得税）**；有 **Convenience of the Employer  sourcing rule（雇主便利原则，对非居民远程工作征税）**；有 **Inheritance Tax（继承税，按受益人与死者关系）**，但 **Estate Tax 自 2018-01-01 起取消**；与 PA 有 **Reciprocal Income Tax Agreement（通勤互免）**。
- 关键机关：税务=New Jersey Division of Taxation（nj.gov/treasury/taxation）；实体/企业注册与 UCC=Division of Revenue and Enterprise Services（DORES，nj.gov/treasury/revenue）；失业/残障=NJ Department of Labor and Workforce Development。
- 新州税务系统正升级（New Jersey Tax Portal，分阶段）；房产税由市/县征收，州有 Property Tax Relief（ANCHOR / Stay NJ / Senior Freeze）项目。
- state_specific_laws: []：LLCTA 是纽约州法，新州无对应；联邦 BOI 属联邦层。isolation_terms 已把 NY 专属词列入——NJ 回答若出现这些词即 FAIL（注意：Convenience of Employer 是新州明确规则，与 NY 同名不是污染，但回答须指向 NJ 官方规则）。
- nj/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除。
