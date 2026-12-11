# State Pack Template — 新增一个州的标准模板与完成标准

目标：之后只需一句"添加 [州名]"，即可按本模板扩展。扩展时**只生成被要求的州**，不提前生成其他州内容。

## 扩展触发语

用户说"添加 [州名]"或"扩展 [州名]"时：
1. 确认州名与缩写（含 DC 作为辖区处理）。
2. 按下列 1–8 步创建 `references/<state>/` 目录、`references/catalogs/<state>.md` 分区，并在全局 `topic-catalog.md`、`SKILL.md` 的 scope gate 与 description 中登记该州。
3. 完成后按"完成检查表"自查，再告知用户。

---

## 0. 州情配置 `<state>/profile.md`（必须先填，决定文件变体与专属段落）

新增州时先写 `profile.md`，用声明式配置替代逐州散文例外。机检脚本据此校验文件齐备性与跨州隔离。三字段：

```yaml
state: CA                       # 州缩写
state_name: California
local_layer_type: local-surcharge-only   # 三选一，见下
state_specific_laws: []         # 该州专属法清单；无则 []
# 示例 NY: state_specific_laws: [LLCTA]  —— 仅 NY 有，绝不迁移到其他州
file_variants:
  local_layer: local-overview.md        # 由 local_layer_type 决定
```

`local_layer_type` 取值与对应地方层文件（基础 16 文件之外的第 17 个文件）：

| 取值 | 含义 | 地方层文件 | 已验证州 |
|---|---|---|---|
| `city-income-tax` | 有显著城市/地方所得税层（如 NYC、Yonkers） | `local-<city>.md`（可多个） | NY |
| `local-surcharge-only` | 无城市所得税，只有地方销售税附加区 / 房产税 / 商业执照 | `local-overview.md` | CA（试点） |
| `none` | 无显著地方层 | 不建地方层文件（明确说明即可） | — |

**约束**：
- `state_specific_laws` 只写该州经官方来源确认的专属法。NY 的 LLCTA 是纽约州法，**绝不迁移到其他州**；其他州包只保留联邦 BOI（联邦层，非州法）。
- 未填 `profile.md` 就建州包 → 完成检查表不通过。
- 本阶段 profile 只填试点已验证的两条（NY = city-income-tax + LLCTA；CA = local-surcharge-only + 空专属法），不臆造更多取值。

---

## 1. 机关清单（必须先列全，检索官方来源）

为每个角色找到该州官方机关（用官方英文名 + 官网域名），至少覆盖：

| 角色 | 需确认的机关 | 该州名称（待填） |
|---|---|---|
| 公司注册 / 州务卿 | Secretary of State / Corporation Division | `<待填>` |
| 州税务机关 | Department of Revenue / Taxation | `<待填>` |
| 地方税务机关（州内主要城市 / 县） | City / County revenue or finance dept | `<待填>` 或注明无 |
| 劳工机关 | Department of Labor / Workforce | `<待填>` |
| 工伤 / 失业 / 家庭假 | Workers' Comp board / UI agency / Paid Leave | `<待填>` |
| 行业监管（酒 / 大麻 / 金融 / 健康） | ABC / Cannabis / DFS / DOH 对应机关 | `<待填>` |
| 慈善 / 非营利监管 | Attorney General charity division | `<待填>` |
| 统一商业入口 | State business portal（类似 Business Express） | `<待填>` |
| 无人认领财产 | State Comptroller / Treasurer / Unclaimed Property | `<待填>` |
| 联邦（跨州共用，不重复建） | IRS / FinCEN / SSA / DOL | 联邦白名单 |

## 2. 官方来源白名单（`<state>/sources.md`）

- 按 `source-policy.md` 的 L1–L4 分级列出该州机关官网域名与关键入口 URL。
- 每条注明：机关、入口用途、税年 / 更新时间、访问日期。
- 联邦官方域名沿用 `source-policy.md` 白名单，不重复列。
- **只有白名单内域名可作为关键结论来源。**

## 3. topic-catalog 构建步骤（必须执行，参照 `topic-catalog.md` 的方法）

1. 检索该州公司注册机关的全部服务清单（主干一）。
2. 检索该州税务机关 Business 与 Individuals 入口（主干二）。
3. 检索劳工、工伤、行业监管、慈善机关、统一商业入口、主要地方机关（主干三）。
4. 对照商业服务机构常见服务补充主题（标注 `[商业服务机构常见]`）。
5. 在 `topic-catalog.md` 中新增该州分区，每个主题标注：大类、主管机关、对应 `<state>/*.md`、覆盖状态。
6. 目录外主题走通用流程并在回答末尾标注"不在已建 catalog 内"。

## 4. 各主题文件清单（`<state>/` 下）

**基础 16 文件（每州必建）+ 1 个按 `profile.md` 选的地方层文件 = 每州 17 文件**。地方层文件由 `local_layer_type` 决定（见第 0 节），不再固定为 `local-<city>.md`。

```
<state>/
├── profile.md               # 州情配置（第 0 节；不计入 16 文件）
├── overview.md              # 税制与机关总览
├── sources.md               # 官方来源白名单与入口
├── income-tax.md            # 含居民认定；地方层单列在地方层文件
├── business-tax.md          # 公司税、地方企业税、pass-through
├── sales-use-tax.md
├── employer-payroll.md
├── property-tax.md
├── estate-tax.md
├── real-estate-transfer.md
├── special-taxes.md
├── entity-registration.md   # 只含联邦 BOI；州专属披露法见 state_specific_laws
├── licenses-permits.md
├── tax-administration.md
├── credits-incentives.md
├── other-compliance.md
├── verification-notes.md    # 该州特有易错点 + 第二来源类型
│
└── 地方层文件（按 profile 选其一，第 17 个主题文件）：
    local-<city>.md          # local_layer_type = city-income-tax（如 NY）
    local-overview.md        # local_layer_type = local-surcharge-only（如 CA）
    （不建）                  # local_layer_type = none，仅说明
```

每个文件只放：概述、负责机关、关键概念、常见表格（经检索确认）、官方入口链接、已知易错点、检索关键词建议、建议交叉核对的第二来源类型。**不写死税率、门槛、截止日、表格号。**

**深链要求（试点结论下调）**：每个主题文件 ≥2 个经实际打开验证的二级深链（首页链接不算；失败页记入 `<state>/inventory-log.md`，严禁作来源）。加州试点实测官方页面失败率约 45%，凑 3 个不现实，省下的预算放在"每机关至少 1 个可用入口 + 失败页明示"。机检脚本 `validate_catalog.py` 判据已同步为 ≥2。

## 5. 跨州隔离检查项（强制）

- [ ] 新增州的回答中，管辖层级标注为该州 / 该州地方 / 联邦，绝不出现"NY"字样或纽约规则。
- [ ] 来源域名全部在该州 `sources.md` 白名单或联邦白名单内。
- [ ] 未把纽约的地方税（NYC / Yonkers / MCTMT / PTET 等）迁移到新州。
- [ ] `state_specific_laws` 只含本州专属法；NY 的 LLCTA 未出现在其他州包中。
- [ ] 地方层文件与 `profile.md` 的 `local_layer_type` 一致（city-income-tax → `local-<city>.md`；local-surcharge-only → `local-overview.md`）。
- [ ] 表格号全部在新州官方页面核实，未沿用纽约表格号。
- [ ] 居民认定 / nexus / 地方分层按新州规则重做，不复用纽约结论。
- [ ] 用户在新州问题中提及他州经验时，明确指出"他州规则不适用于本州"。
- [ ] `SKILL.md` scope gate 已加入新州；其他州仍走"不套用 + 指向官方机关 + 通用流程"。

## 6. 完成检查表

- [ ] 机关清单 10 类角色全部填写（或注明该州无对应机关）。
- [ ] `<state>/profile.md` 已填，三字段齐全且与试点已验证取值一致。
- [ ] `<state>/sources.md` 白名单建立，含入口 URL、用途、访问日期。
- [ ] `catalogs/<state>.md` 分区建立并在全局 `topic-catalog.md` 登记一行；主题数 ≥ 初始清单，含覆盖状态。
- [ ] 基础 16 + 1 地方层文件全部存在（共 17 主题文件），每个含"已知易错点"与"建议交叉核对的第二来源类型"，且每个 ≥2 经打开的深链。
- [ ] 无写死税率 / 门槛 / 截止日 / 表格号。
- [ ] 跨州隔离检查项全部通过。
- [ ] `evals/<state>-test-cases.md` 建立（≥30 用例，参照 NY 测试集结构）。
- [ ] 运行 `quick_validate.py` 校验通过。
- [ ] 在 `topic-catalog.md` 更新统计与该州覆盖状态。

## 7. 渐进披露原则

- `SKILL.md` 保持精简（<500 行），新增州只加一行 scope gate 说明与一处 description 更新。
- 所有细节留在 `<state>/` 与 `topic-catalog.md`，按需读取。

## 8. 不做的事

- 不提前生成未被要求的州内容。
- 不复用纽约的具体规则、表格号、地方税结论或 LLCTA 等州专属法。
- 不臆造 `profile.md` 取值：本阶段只验证过 `city-income-tax`（NY）与 `local-surcharge-only`（CA）。
- 不从记忆填写税率 / 门槛 / 日期 / 表格号。
