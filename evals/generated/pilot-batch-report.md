# 阶段 C 试点批次汇报（2026-12-15）

## 批次范围
4 个辖区：OH（市政所得税 + CAT）、DC（州地合一）、OR（无一般销售税）、LA（parish 层级）。
选择依据：阶段 C 前置核查确认 OH/DC 结构差异最突出，LA 教区层级成立，OR 差异维度单一但明确；四者均为"结构差异最大"的代表，故全部纳入试点，未替换。

## 新增文件清单（每州 12 个，共 48 个）
`references/states/<st>/` 下：`pack-data.yaml`、`profile.md`、`overview.md`、`income-tax.md`、`sales-use-tax.md`、`business-entity.md`、`local-overview.md`、`employer-payroll.md`、`facts.md`、`sources.md`、`catalog.md`、`inventory-log.md`（试点增强，含证据摘录）。
`evals/states/<st>-test-cases.md`（每州 6 条，共 24 条）。
合计写入 52 个文件。`pack-data.yaml` 为唯一数据源，`gen_batch_pack.py --check` 验证两次生成逐字节一致。

## 注册表变更
- coverage：OH/DC/OR/LA 由 `none` → `basic`；pack_path 补齐。
- 新字段（阶段 B schema v3）同步：`sst_status`（OH=full，DC/OR/LA=none）、`income_tax_type`、`convenience_rule`（均 unknown 或 own_doctrine，verified=false）、`domain_status`（试点首轮全部 verified=false）、`reciprocity`（引用 reciprocity.yaml，OR 沿用 unknown）、`local_layer` 三态（DC=none；OH/OR/LA=列表）。
- 互惠注册表 `interstate/data/reciprocity.yaml`：四辖区已有条目；OH 落在 PA-OH 州对（PA 侧 verified=true、OH 侧 unverified）。

## 降级清单
- 断言层（`validate_claims.py --apply`，审计 `evals/generated/claim-downgrades.tsv`）：
  - 阶段 A/B：78 条 A→C（首页/索引来源、无 inventory-log、主题路径不符）。
  - 阶段 C 试点重生后：4 条 A4 首页来源（oh/dc/or/la 州务卿/注册机关首页）A→C。
  - 当前复检：应降级 0 条。
- 特殊：OR「无一般销售税」因 DOR 页直连失败、正文来自缓存 → C 级并在 inventory-log 明示，未标 A。
- MD A4（阶段 A）Comptroller 首页来源 → C；NC B1（Mecklenburg 地方税，主题不符来源）→ D。

## 未核实清单
- OH：市级所得税具体市镇清单与费率（thefinder.tax.ohio.gov 未逐一打开）；CAT 的 2025 HB 96 细节（免税额/最低税）。
- DC：个税税率表与标准扣除（按年度 tax book 现查）；unincorporated business tax 门槛；DLCP 实体注册页未取得正文。
- OR：CAT 门槛与税率；地方企业税（Portland Business License / Multnomah BIT）；DOR 销售税页直连失败待现场复核。
- LA：各 parish 地方销售税率（LATA 现查）；LA franchise tax 税基与废止状态（本包未作结论）。
- 以上均在 facts.md D 类或 pack-data.yaml `unverified`，回答时按"仍需核实"呈现。

## 与已有州包的冲突
- **无规则冲突**：四辖区均新登记为 basic，未与 9 full + 10 basic 既有州的 facts 断言矛盾。
- **interstate 层同步**：OH 的 PA-OH 互惠州对已在 reciprocity.yaml（PA 侧已核）；DC/OR/LA 的互惠状态为 unknown，不得写成"无互惠"。SST 状态已入注册表（OH full，其余 none），销售税 nexus 文档已改为从注册表生成。便利规则：四州 registry 均为 unknown/own_doctrine 且 verified=false，未臆造结论。
- **机检**：validate_catalog 23 个/0 降级、validate_claims 23 个/0 降级、staleness 0 问题、scan_hardcoded 0 命中、validate_output self-test OK、gen --check 14 数据源可重复，全绿。

## 下一步（批量扩展规则）
每批 ≤6 辖区、每批过全部校验脚本并同步 interstate 层。剩余 28 个 `none` 辖区；建议优先级：先补互惠/SST/便利规则已核实的高可达州（如 MI/WI/IN/KY/VA/WV/OH 周边），再处理结构特殊但来源可达性差的州。不可一次性全升 basic。
