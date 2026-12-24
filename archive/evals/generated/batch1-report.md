# 阶段 C 第一批批量扩展汇报（2026-12-16）

## 批次范围与选择依据

6 个辖区：MI / WI / IN / KY / VA / WV。选择依据：均已有互惠州对登记在 `interstate/data/reciprocity.yaml`（IL-MI、IL-WI、PA-IN、IL-KY、PA-VA、PA-WV），跨州层同步成本最低；其中 MI/WI/IN/KY/WV 为 SST full 成员，VA 为 none。符合"每批 ≤6"约束。

## 新增文件清单（78 个）

每州 12 个：`references/states/<st>/` 下 `pack-data.yaml`、`profile.md`、`overview.md`、`income-tax.md`、`sales-use-tax.md`、`business-entity.md`、`local-overview.md`、`employer-payroll.md`、`facts.md`、`sources.md`、`catalog.md`、`inventory-log.md`，共 72 个。
每州 1 个：`evals/states/<st>-test-cases.md`（6 条用例），共 6 个。
生成可重复性：`gen_batch_pack.py --check` 对 20 个数据源 × 11 文件连续两次生成差异 0。

## 注册表变更

- coverage：MI/WI/IN/KY/VA/WV 由 `none` → `basic`；补 `pack_path`、`last_verified`、`review_by`（按波动程度错开至 2027-05-16 / 06-16 / 06-20 / 07-16 / 08-16 / 09-16）。
- schema v3 字段全补：`sst_status`（MI/WI/IN/KY/WV=full，VA=none，均 `verified: false`，因 SST 名单本轮只在搜索缓存命中）、`income_tax_type`（MI/IN/KY=flat，WI/VA/WV=graduated；MI/IN 已打开官方页故 verified=true，其余 false）、`convenience_rule`（全部 unknown、verified=false）、`reciprocity`（分别引用上述六对，verified=true）、`local_layer`（全部列表三态，无 one/none 误标）、`domain_status`（按 official_domains 生成；MI/IN 实际打开的域 verified=true，其余 false）。
- 域名补充：KY 加 `sos.ky.gov`、VA 加 `scc.virginia.gov`、WV 加 `sos.wv.gov`，避免实体注册机关 URL 主机落在本州域名之外。
- 覆盖统计：**9 full / 20 basic / 22 none**。

## 降级清单

- 自动降级（`validate_claims.py --apply`，审计 `evals/generated/claim-downgrades.tsv`）：15 条 A→C，原因 `home_or_index_url=5`、`topic_path_mismatch=10`。
- 人工追加降级：11 条 A→C，原因 `cached_evidence_not_direct_open`（MI A3；IN A2/A3/A4；KY A2/A5；VA A3/A5；WV A1/A2/A5）。机检只看形式条件，不能识别"正文来自缓存但 URL/主题合规"，故必须人工补降。
- 当前 A 级断言仅 8 条：MI A1/A2/B1-1/B1-2、IN A1/A5/B1-1/B1-2，均有实际打开的官方深链与 inventory-log 摘录。
- 其余四州（WI/KY/VA/WV）本批无 A 级断言。

## 未核实清单

- MI：LARA 实体注册页、Treasury 预扣专章页未取得正文；底特律市所得税适用市镇与费率待查。
- WI：DOR 全部核心页 WebFetch 直连失败，正文来自缓存；征县销售税的具体县清单、DFI 注册页、DWD 失业保险页待现场复核。
- IN：SOS 注册页正文未取得；县所得税率按 Departmental Notice #1 现查；失业保险机关与工资基数未取得正文。
- KY：DOR 页面直连失败；LLET 税基/门槛/废止状态本包不作结论；地方 occupational license fee 市镇清单未取得官方清单。
- VA：核心页直连失败；个税税率表与标准扣除按 tax book 现查；reciprocity 官方页存在性未确认（互惠结论改引 reciprocity.yaml）；SCC 注册页与地方 BPOL 清单未取得正文。
- WV：核心页直连失败；BOT 适用市镇与费率、地方销售税叠加细节、SOS 注册页待现场复核。

## 与已有州包 / interstate 层的冲突

- **无规则冲突**：六辖区均为新登记 basic，与 9 full + 14 basic 既有州的 facts 断言无矛盾。
- 互惠：六对州对已在 `reciprocity.yaml`，本批未改数据；表述一律为 known_pairs，未写成"无互惠"。
- SST/SSTVD：`sst_status` 只记成员资格；SSTVD 参与状态单独存 `interstate/data/sstvd.yaml`（IN/KY/MI 列于 2026-12-02 名单但 `verified: false`，WI/VA/WV 未列），两层未混用。
- 便利规则：六州均为 `unknown`、未核实，未臆造结论；`remote-work-sourcing.md` 无需改动。
- 机检：catalog 29 个/0 降级；claims 29 个/0 应降级；hardcode 368 文件 0 命中；staleness 414 文件 0 问题；output self-test OK；gen --check 20 数据源一致；scaffold self-test OK。

## 下一步

1. 安排独立人工现场复核 WI/KY/VA/WV 的缓存证据（特别是 WI 互惠、KY 使用税抵免边界、VA 预扣登记、WV 2026 税率）；OR 试点页复核仍未完成。
2. 剩余 22 个 `none` 辖区按每批 ≤6 继续，优先顺序仍为跨州层已有数据、官方页可达性高者。
3. 当前盲审为执行者自查（`batch1-review`），正式发布前须补独立评审记录。
