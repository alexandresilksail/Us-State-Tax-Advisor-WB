---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# NJ Profile — 新泽西州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: NJ
state_name: New Jersey
coverage: full
pack_path: states/nj
local_layer: [local_property]
exclusive_regimes:
  - "Gross Income Tax"
  - "Convenience of the Employer"
  - "Inheritance Tax"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明
- `local_layer: [local_property]`：新州**无城市所得税层**；地方层为市/县房产税与地方执照。故地方层文件为 `local-overview.md`。
- 新州核心州情：有 Gross Income Tax（州个人所得税）；有条件性（对等性）Convenience of the Employer sourcing rule：对同样设便利规则之州的非居民沿用其居民州规则；有 Inheritance Tax（继承税，按受益人与死者关系），但 Estate Tax 自 2018-01-01 起取消；与 PA 有 Reciprocal Income Tax Agreement（通勤互免，仅限工资类，不含地方工资税）。
- 关键机关：税务=New Jersey Division of Taxation（nj.gov/treasury/taxation）；实体/企业注册与 UCC=Division of Revenue and Enterprise Services（DORES，nj.gov/treasury/revenue）；失业/残障=NJ Department of Labor and Workforce Development。
- 新州税务系统正升级（New Jersey Tax Portal，分阶段）；房产税由市/县征收，州有 Property Tax Relief（ANCHOR / Stay NJ / Senior Freeze）项目。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state NJ` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- nj/inventory-log.md 记录本次实际打开的官方页面；推测未验证 URL 已剔除。
