---
last_verified: 2026-12-11
review_by: 2027-12-11
watch: "共享层：通用方法论与模板，随州包结构与注册表字段变化同步更新"
---

# State Pack Template — 新增一个辖区的标准模板与完成标准

目标：之后只需一句「添加 [州名]」，即可按本模板扩展。扩展时**只生成被要求的辖区**，不提前生成其他辖区内容。

## 扩展触发语

用户说「添加 [州名]」或「扩展 [州名]」时：
1. 确认州名与缩写（DC 作为独立辖区处理，不并入任何州）。
2. **先在 `references/jurisdictions.yaml` 登记**，再用 `evals/scripts/scaffold_state.py` 建骨架，然后才写内容。顺序不得颠倒——注册表是唯一事实来源，先建目录再补登记必然漏字段。
3. 完成后按「完成检查表」自查，再告知用户。

---

## 0. 第一步永远是注册表

`references/jurisdictions.yaml` 是唯一注册表。新增辖区先加一条：

```yaml
  - code: XX
    name_en: "State Name"
    name_zh: "中文名"
    coverage: none              # 起始一律 none；内容建完再升级，禁止先写 full
    pack_path: "states/xx"      # coverage: none 时可留空或指向未来路径
    agencies:
      - {role: tax, name: "...", url: "..."}
      - {role: entity_registration, name: "...", url: "..."}
      - {role: labor_unemployment, name: "...", url: "..."}
    official_domains:
      - "xx.gov"
    local_layer: []             # 多值特征，见下；无地方层则空列表
    exclusive_regimes: []       # 经官方来源确认的专属制度名与别名
    last_verified: "YYYY-MM-DD"
```

**`coverage` 三档**：`full` 完整州包可走完整流程；`basic` 有包但深度有限、回答须披露；`none` 只登记机关与域名、无任何规则内容。**不得为了让脚本好过而把 `none` 写成 `full`。**

**`local_layer` 多值特征**（可多选，与 `profile.md` 必须一致）：

| 取值 | 含义 |
|---|---|
| `city_income` | 主要城市另征所得税类税种（如费城 Wage/NPT/BIRT） |
| `county_income` | 县级所得税 |
| `municipal_income_multi` | 多市镇各自征收、由集中征管体系管理（如 Act 32） |
| `local_sales` | 地方销售税附加 |
| `local_gross_receipts` | 地方总收入税（如部分城市的 local B&O） |
| `local_transfer` | 地方不动产转让税 |
| `occupational_license` | 职业/营业许可类地方税（如 LST） |
| `local_property` | 地方房产税 |

**`exclusive_regimes`**：只写该辖区经官方来源确认的专属制度名与别名。任何辖区的专属制度**绝不迁移到其他辖区**；联邦制度（如 BOI）属联邦层，不算任何州法。

---

## 1. 州情配置 `states/<st>/profile.md`

```yaml
state: XX
state_name: State Name
coverage: full|basic
pack_path: states/xx
local_layer: [local_sales, local_property]
exclusive_regimes:
  - "制度名"
file_variants:
  local_layer: local-overview.md   # 地方层文件；无地方层则写 none
```

约束：
- `local_layer` / `exclusive_regimes` 必须与注册表**逐项一致**，机检会比对。
- 未填 `profile.md` 就建州包 → 完成检查表不通过。
- 不得臆造特征取值：只填官方来源能确认的项。

---

## 2. 机关清单（先列全，再检索官方来源）

| 角色 | 需确认的机关 | 该州名称（待填） |
|---|---|---|
| 公司注册 / 州务卿 | Secretary of State / Corporation Division | `<待填>` |
| 州税务机关 | Department of Revenue / Taxation | `<待填>` |
| 地方税务机关（州内主要城市 / 县） | City / County revenue or finance dept | `<待填>` 或注明无 |
| 劳工机关 | Department of Labor / Workforce | `<待填>` |
| 工伤 / 失业 / 家庭假 | Workers' Comp board / UI agency / Paid Leave | `<待填>` |
| 行业监管（酒 / 大麻 / 金融 / 健康） | ABC / Cannabis / DFS / DOH 对应机关 | `<待填>` |
| 慈善 / 非营利监管 | Attorney General charity division | `<待填>` |
| 统一商业入口 | State business portal | `<待填>` |
| 无人认领财产 | Comptroller / Treasurer / Unclaimed Property | `<待填>` |
| 联邦（共用，不重复建） | IRS / FinCEN / SSA / DOL | 见 `federal/agencies.md` |

---

## 3. 官方来源白名单 `states/<st>/sources.md`

- 按 `source-policy.md` 的 L1–L4 分级列出该州机关官网域名与关键入口 URL。
- 每条注明：机关、入口用途、页面更新时间、访问日期。
- 联邦官方域名沿用 `federal/agencies.md`，不重复列。
- **只有白名单内域名可作为关键结论来源**；失败页与推测 URL 记入 `inventory-log.md`，严禁作来源。

## 4. catalog 构建步骤

1. 检索该州公司注册机关的全部服务清单（主干一）。
2. 检索该州税务机关 Business 与 Individuals 入口（主干二）。
3. 检索劳工、工伤、行业监管、慈善机关、统一商业入口、主要地方机关（主干三）。
4. 对照商业服务机构常见服务补充主题（标注 `[商业服务机构常见]`）。
5. 在 `states/<st>/catalog.md` 建主题表：主题、主管机关、对应文件（路径相对 `references/states/`）、状态。
6. `专题级` 必须过机检（见第 6 节判据）；过不了的写 `导航级`，不要硬凑。
7. 目录外主题走通用流程，并在回答末尾标注「不在已建 catalog 内」。

## 5. 主题文件清单

**两档包型，按 `coverage` 选其一，不得混用：**

| 档位 | 文件数 | 适用 | 生成方式 |
|---|---|---|---|
| **标准包 `full`** | 17 主题 + 4 辅助 | 主力辖区，证据链完整、专题粒度细 | `scaffold_state.py` 建骨架后手写 |
| **精简包 `basic`** | 9 主题 + 1 目录 | 扩展辖区，覆盖结构与地方层骨架，深度如实披露 | 新建 `states/<st>/pack-data.yaml`，`gen_batch_pack.py` 遍历目录生成（可重复） |

**精简包（basic）结构**——固定 10 个文件，多一个都不加：

```
states/<st>/
├── profile.md            # 州情配置：coverage=basic / local_layer / exclusive_regimes
├── overview.md           # 三层框架与州情要点
├── income-tax.md         # 个税（含"本州不征"的写法）
├── sales-use-tax.md      # 销售与使用税（含"无销售税"的写法）
├── business-entity.md    # 企业层税 + 实体注册（注册与税务两条线）
├── local-overview.md     # 地方层（地方销售税 / 地方所得税 / 房产税）
├── employer-payroll.md   # 预扣与劳动税
├── facts.md              # 断言清单（A/B/C/D），唯一允许写数值的地方
├── sources.md            # 官方白名单 + 本次命中记录（含 inventory 职能，不另建 inventory-log）
└── catalog.md            # 目录：5 行专题级（每行独占一个文件）+ 2 行导航级
```

精简包的四条硬约束：

1. **不写数值**：金额、税率、门槛、表格编号只允许进 `facts.md` 的 B 类行；主题文件一律写"按官方现查"。
2. **5 行专题级封顶**：每行引用一个主题专文（个税 / 销售税 / 企业实体 / 地方层 / 预扣）。判据 v4 只看"有无专文"，不再要求独占文件；质量由断言层 `validate_claims.py` 评定，不需要也不允许把目录切得更细。
3. **未核验项写进 `facts.md` 的 D 类**（待核实），并在回答中以"仍需核实"呈现，不得当作结论。
4. **升级路径**：精简包要升 `full` 时，按标准包清单补齐缺失主题文件（credits / audit / special-taxes /
   real-estate-transfer / property-tax / licenses-permits 等），再在 catalog 里逐条过机检；不升级就保持 `basic`。

---


**基础 16 + 1 个地方层文件 = 每州 17 个主题文件**：

```
states/<st>/
├── profile.md               # 州情配置（不计入 16）
├── facts.md                 # 断言清单（不计入 16；见第 6 节，必建）
├── overview.md              # 税制与机关总览
├── sources.md               # 官方来源白名单与入口
├── inventory-log.md         # 实际打开过的页面（证据，只追加）
├── verification-notes.md    # 待核实项 + 官方口径冲突
├── income-tax.md            # 含居民认定；地方层单列
├── business-tax.md          # 公司税、地方企业税、pass-through
├── sales-use-tax.md
├── employer-payroll.md
├── property-tax.md
├── estate-tax.md
├── real-estate-transfer.md
├── special-taxes.md
├── entity-registration.md   # 州专属披露法写在本文件并登记进 exclusive_regimes
├── licenses-permits.md
├── tax-administration.md
├── credits-incentives.md
├── other-compliance.md
└── 地方层文件（按 local_layer 选）：
    local-overview.md        # 通用（大多数州）
    local-<city>.md          # 单一城市地方层特别复杂时（如 NY → local-nyc.md）
    （不建）                  # local_layer 为空，只在 overview 说明
```

每个文件只放：概述、负责机关、关键概念、常见表格（经检索确认）、官方入口、已知易错点、检索关键词、建议交叉核对的第二来源类型。**不写死税率、门槛、截止日、金额、计价单位。**

**来源要求（判据 v4 / 规则 15）**：主题文件的每个关键断言须指向**具体非首页页面**，且该页面在本辖区 `inventory-log.md` 有实际打开记录与摘录——A 级三条件由 `validate_claims.py` 自动检查，不满足降 C。首页、语言首页、纯锚点不算专属 URL；"域名可达但正文未取得"只能 C/D。官方页面失败率高时，把预算放在「每机关至少 1 个可用深链 + 失败页明示」，不要为凑数编 URL。否定性存在断言（"无某税"）须有官方税种清单作证，否则降 D（规则 14）。

## 6. `facts.md` 断言清单（必建）

格式固定：

```markdown
## A. 结构性断言（不随税年变化）
| # | 断言 | 来源 | tier | 核验 | 复核 |

## B. 数值型断言
### B1 已实查（存档对照；回答仍须现查）
### B2 不固化（须现查，禁止凭记忆）

## C. 官方口径冲突 / 待核实
| # | 断言 | 冲突详情 | 来源 | tier | 处理 |

## D. 待核实（无官方确认前不得作为结论）
```

- tier：**A→高、B→中、C→低（须标"待核实"）、D→不可用（禁止引用）**。
- 每条断言必须有来源 URL；无来源者删除或降入 D。
- **这是唯一允许出现写死数值的地方**（连同 `inventory-log.md`）。

## 7. 跨州隔离检查项（强制）

- [ ] 回答中的管辖层级只标：该州 / 该州地方 / 联邦 / 跨州（引用 `interstate/`）。
- [ ] 来源域名全部在该州 `official_domains`、联邦白名单或 `interstate/` 的非州属来源内。
- [ ] 未把其他辖区的地方税或专属制度迁移到新州（按注册表 `exclusive_regimes` 核对）。
- [ ] 其他辖区的专属制度名未出现在本州主题文件的规则表述中（举例说明时须明确标注"他州"）。
- [ ] 地方层文件与 `profile.md` / 注册表的 `local_layer` 一致。
- [ ] 表格号全部在新州官方页面核实，未沿用其他辖区表格号。
- [ ] 居民认定 / nexus / 分摊 / 地方分层按新州规则重做，不复用其他辖区结论。
- [ ] 用户在新州问题中提及他州经验时，明确指出「他州规则不适用于本州」，跨州部分转 `interstate/`。

## 8. 完成检查表

- [ ] 注册表已登记，`coverage` 与 `local_layer` / `exclusive_regimes` 齐全。
- [ ] 机关清单 10 类角色全部填写（或注明该州无对应机关）。
- [ ] `profile.md` 已填，与注册表逐项一致。
- [ ] `sources.md` 白名单建立，含入口 URL、用途、访问日期。
- [ ] `facts.md` 已建，A/B/C/D 四节齐全，无无源断言。
- [ ] `catalog.md` 已建；`专题级` 行全部通过机检，其余为 `导航级`。
- [ ] 基础 16 + 1 地方层文件全部存在，每个含「已知易错点」与「第二来源」段、≥2 深链（机检底线 ≥1）；至少 1 个文件为本行独占。
- [ ] 每个 `.md` 都有 frontmatter：`last_verified` / `review_by` / `watch`。
- [ ] 无写死税率 / 门槛 / 截止日 / 金额（`scan_hardcoded.py` 干净）。
- [ ] 跨州隔离检查项全部通过。
- [ ] `evals/states/<st>-test-cases.md` 建立（≥30 用例，含 intake、隔离、核心事实、来源、离线、期限）。
- [ ] 三个脚本全绿：`validate_catalog.py`、`check_staleness.py`、`scan_hardcoded.py`。
- [ ] `quick_validate.py` 通过；`coverage` 按实际深度定档（不得虚标）。

## 9. 渐进披露

- `SKILL.md` 保持精简（<500 行）。新增辖区**不在 SKILL.md 里加实体规则**，只在注册表登记。
- 所有细节留在 `states/<st>/` 与 `jurisdictions.yaml`，按需读取。

## 10. 不做的事

- 不提前生成未被要求的辖区内容。
- 不复用其他辖区的规则、表格号、地方税结论、专属制度名。
- 不臆造 `profile.md` 或注册表取值。
- 不从记忆填写税率 / 门槛 / 日期 / 金额 / 表格号。
- 不为过机检而堆链接、堆关键词、虚标 `coverage`。
