---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "州情配置（coverage / local_layer / exclusive_regimes）是否仍与官方一致"
---
# 俄亥俄州（OH）州情配置

> **精简包（coverage: basic）**：覆盖机关、税种结构与地方层骨架；金额、税率、门槛、表格编号一律按官方现查，本包不给数值（已核验的数值集中在 `facts.md` 的 B 类行）。

```yaml
code: OH
name_en: "Ohio"
name_zh: "俄亥俄州"
coverage: basic
pack_path: "states/oh"
local_layer: [municipal_income_multi, local_sales, local_property]
exclusive_regimes:
  - "Commercial Activity Tax (CAT)"
  - "municipal income tax"
```

- `local_layer: [municipal_income_multi, local_sales, local_property]`：多市镇各自征所得税；地方销售与使用税（州以下层级另行加征）；地方房产税（县/市评估与征收）。地方层文件为 `local-overview.md`，不得把别州的税种写进本州地方层。
- `exclusive_regimes`：Commercial Activity Tax (CAT)、municipal income tax。这些名称属于本州；他州回答里出现同类制度时，按 `references/interstate/` 处理，不得互相套用。
- **隔离性**不用词表黑名单：`evals/scripts/validate_output.py --state <代码>` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单，或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN。
- **深度声明**：本包 9 个主题文件（标准包为 17），不含 credits/incentives、audit、special-taxes、real-estate-transfer 等专章；遇到这些主题按 Step 1 澄清，并指向官方入口，不得用别州规则填补。

## 机关

| 角色 | 机关 | 官方入口 |
|---|---|---|
| 税务 | Ohio Department of Taxation | https://tax.ohio.gov |
| 实体注册 | Ohio Secretary of State | https://ohio.gov/business |

## 与联邦层的关系

- 联邦层（IRS / FinCEN / DOL 等）先定框架，州层在其上叠加；两者不可互相替代。
- 联邦白名单与常见入口见 `references/federal/agencies.md`；跨州问题见 `references/interstate/`。
