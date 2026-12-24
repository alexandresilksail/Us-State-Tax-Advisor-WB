---
last_verified: "2026-12-16"
review_by: "2027-05-16"
watch: "州情配置（coverage / local_layer / exclusive_regimes）是否仍与官方一致"
---
# 印第安纳州（IN）州情配置

> **精简包（coverage: basic）**：覆盖机关、税种结构与地方层骨架；金额、税率、门槛、表格编号一律按官方现查，本包不给数值（已核验的数值集中在 `facts.md` 的 B 类行）。

```yaml
code: IN
name_en: "Indiana"
name_zh: "印第安纳州"
coverage: basic
pack_path: "states/in"
local_layer: [county_income, local_property]
exclusive_regimes:
  - "Indiana adjusted gross income tax"
```

- `local_layer: [county_income, local_property]`：地方所得税（县/市在州个税之外另征）；地方房产税（县/市评估与征收）。地方层文件为 `local-overview.md`，不得把别州的税种写进本州地方层。
- `exclusive_regimes`：Indiana adjusted gross income tax。这些名称属于本州；他州回答里出现同类制度时，按 `references/interstate/` 处理，不得互相套用。
- **隔离性**不用词表黑名单：`evals/scripts/validate_output.py --state <代码>` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单，或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN。
- **深度声明**：本包 9 个主题文件（标准包为 17），不含 credits/incentives、audit、special-taxes、real-estate-transfer 等专章；遇到这些主题按 Step 1 澄清，并指向官方入口，不得用别州规则填补。

## 机关

| 角色 | 机关 | 官方入口 |
|---|---|---|
| 税务 | Indiana Department of Revenue | https://www.in.gov/dor |
| 实体注册 | Indiana Secretary of State | https://www.in.gov/sos |

## 与联邦层的关系

- 联邦层（IRS / FinCEN / DOL 等）先定框架，州层在其上叠加；两者不可互相替代。
- 联邦白名单与常见入口见 `references/federal/agencies.md`；跨州问题见 `references/interstate/`。
