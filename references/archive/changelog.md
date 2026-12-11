---
last_verified: 2026-12-11
review_by: 2099-12-31
watch: "历史存档，仅追溯时参考，不再主动维护"
---

# Changelog — 目录与机检历史（过程文档，非规则）

本文件承接原 `topic-catalog.md` 的历史记录。全局索引功能已由 `references/jurisdictions.yaml` 取代。

## 覆盖状态三档定义（保留供参考）

- `full` — 对应 `<state>/*.md` 文件存在，且同时满足：(a) ≥2 个经实际打开验证的深链；(b) 含"已知易错点"与"第二来源/交叉核对"小节；(c) 主题核心词命中分 ≥2（多词实质覆盖）。机检全部通过才可标 full。
- `basic` — 有基础州包与事实清单，但深度有限（如部分主题未达 full 门槛）；回答须披露"该州覆盖深度有限"。
- `none` — 未建内容，仅登记机关与域名；回答只做 Step 1 澄清并指向官方机关。

## 历史记录

- 2026-12-09：原 172 条重评为 200 条（专题级 47 / 导航级 153），新增 25 条，LLCTA 与联邦 BOI 拆分为两个独立主题。详见 `states/ny/catalog.md` 文末"本次重评记录"。
- 2026-12-11：按可机检定义用 `evals/scripts/validate_catalog.py` 对 47 条 `专题级` 逐行自动验证，**47/47 通过，0 条需降级**。三档定义由主观改为可脚本复跑的客观判据。
- 2026-12-11：catalog 由单表改为全局索引 + 每州分区；NY 表格原样迁入分区文件，脚本改为遍历分区。深链判据由 ≥3 调整为 ≥2（加州试点实测官方页面失败率约 45%）。
- 2026-12-11：按"分批做完整核验包"新增 TX / FL / WA 三州。每州 19 文件、catalog 分区、测试用例（TX 32 / FL 34 / WA 33 条）。三州核心州情经官方来源核实；推测性 URL 已替换为已命中深链并记入各州 inventory-log。机检遍历 5 分区，107/107 专题级全部通过。
- 2026-12-11：第二批新增 IL / MA / NJ / PA 四州。每州 19 文件 + catalog 分区 + 测试用例（各 34 条）。机检遍历 9 分区，168/168 专题级全部通过。覆盖辖区达 9。
- 2026-12-11（v2 重构）：目录迁移为 `references/{shared,federal,interstate,states,archive}`；`topic-catalog.md` 由 `references/jurisdictions.yaml` 取代，历史迁至本文件；`evals/` 拆为 `states/ generated/ scripts/`。阶段 1 事实修正：IL 删除 4% surtax（伊州宪法单一税率）、WA 改分层表述（ESSB 6346 2028 起高收入个税 + 诉讼；遗产税调整实为 ESSB 5813）、PA 补费城独立地方税体系、NY 移除 LLCTA 具体日期与"NJ 便利规则不得带入 NY"表述。

## v2 重构（2026-12-11）

**目录**
- 新增 `references/jurisdictions.yaml`（唯一注册表，51 个辖区：9 个 `full` + 42 个 `none`）。
- `references/catalogs/*.md` 与 `topic-catalog.md` 删除，主题分区迁到 `references/states/<st>/catalog.md`。
- 新增 `references/shared/`（共享层）、`references/federal/`、`references/interstate/`、`references/archive/`。
- evals 迁到 `evals/states/` + `evals/scripts/` + `evals/generated/`。
- 删除 `agents/openai.yaml`：WorkBuddy 不读取该文件（二进制与插件内均无加载引用），且其内容已过时
  （仍写"仅纽约州"），留着等于第二份会说谎的覆盖声明。备份见项目 tmp 目录。

**事实修正**
- IL：删除全部"4% 附加税"表述（修宪提案，未生效）；明确单一税率的宪法约束。
- WA：改为分层表述（现行工资不征 / ESSB 6346 自 2028 起对高收入开征且有诉讼）；更正遗产税调整
  归属为 **ESSB 5813**（非 ESSB 6346）；补可选择 PTE 税。
- PA：新增费城独立地方税体系（Wage/Earnings、NPT、BIRT、地方转让税、LST），明确费城不在 Act 32 内；
  删除"无 NYC 式城市所得税"的一刀切表述。
- NY：从 SKILL.md 移除"不得把 NJ convenience 规则引入 NY"的措辞（NY 自有该规则；NJ 无自有规则，
  按居民州规则适用）；LLCTA 具体期限只留在 `ny/facts.md` 与 `ny/entity-registration.md`。

**机制**
- 隔离检查由"词表黑名单"改为**正向来源溯源**（`validate_output.py --state X[,Y]`）；他州
  `exclusive_regimes` 命中仅 WARN。
- 每个 `.md` 加 frontmatter `last_verified` / `review_by` / `watch`；新增 `check_staleness.py`。
- 每州新增 `facts.md` 断言清单（tier A/B/C/D），成为唯一允许固化数值的地方。
- 主题文件写死数值清理（扫描 70 处 → 0 处）。
- `validate_catalog.py` 重写：`facts.md` 存在、frontmatter 完整、≥2 深链（排除首页/语言首页）、
  唯一深链判据（`--strict` 强制）；不达标行 `--apply` 降级为 `导航级`。
- `SKILL.md` 重写：141 行，description 674 字符且不含州名清单与实体事实；scope gate 读注册表三档。
- 新增 `scaffold_state.py`（只建骨架、不写规则、默认不落真实目录）、`gen_cross_cases.py`、
  `scan_hardcoded.py`、`shared/serious-keywords.txt`（与 style-guide、校验脚本共用）、
  `evals/regression-cases.md`、`evals/humor-cases.md`。

## 判据 v3（2026-12-11，三项决定落地）

**① 独占条件改为强制（原为 `--strict` 可选）**
- "唯一"的粒度由 **URL** 改为 **文件**：一行至少引用 1 个只被本行引用的文件。
- 原因：145 个专题级行只挂在 78 个文件上（`ny/entity-registration.md` 被 13 行共用），
  "每专题独占一个 URL"在现有文件结构下无法满足——按 URL 判会把全部行打成导航级（实测仅 16 行存活，CA 归零）。
- 独占条件与"哪一行是专题级"互相依赖，改为**不动点迭代**求解；结果自洽、可复现、只减不增。
- `--strict` 参数移除，改为 `--lenient`（关闭独占条件，不推荐）。

**② 深链阈值 ≥2 → ≥1，并强制"第二来源/交叉核对"段**
- 否定式断言（"无州个人所得税""无 corporate income tax"）天然只有 1 个权威页面，≥2 是判据误伤。
- 编写目标仍为每文件 ≥2 深链，机检底线放宽到 ≥1（见 `shared/state-pack-template.md`）。

**③ 标签变更可审计**
- 新增 `evals/generated/label-history.tsv`（date / state / topic / from / to / reason / note）。
- 只允许把历史降级原因为 `deep_links_lt_2` 的行重新升级；其他原因不自动回涨，避免把覆盖标签往上凑。

**④ 时效口径改为按州比对**
- `check_staleness.py` 不再拿 `meta.last_verified` 去比州包，改为**每州** `last_verified`
  与其州包内最新文件比：注册表更新 → `META-MISMATCH`（抬高核验日），注册表更旧 → `META-LAG`（补记即可）。
- `meta.last_verified` 语义收窄为"注册表结构版本"；注册表 NY 回填为如实的 `2026-12-09`。

**结果**：543 行 catalog，专题级 145 → **54**（CA3 / FL5 / IL9 / MA9 / NJ7 / NY3 / PA8 / TX4 / WA6），
降级 107 行（原因均为 `no_exclusive_file`），恢复 16 行。审计记录 146 条。

**顺带修正**
- 删除 2 处重复行（WA 的 "Small Business B&O Tax Credit / MATC" 与中文名重复；PA 的
  "Philadelphia Allegheny local sales tax" 重复出现两次）——重复行会互相抢独占文件，必须先清。
- NJ 表述与 `facts.md` A6/C1 对齐：NJ **无自有** convenience of employer 规则，
  P.L.2023 c.125 起按**居民州**规则适用（原 catalog 写"为 NJ 官方规则"，自相矛盾）。

## 第二批 10 州（2026-12-11，精简包 basic）

**为什么是精简包**：9 个标准包是 17 主题 + 4 辅助 = 21 文件/州。再抄 10 遍等于 +210 个文件的
同构膨胀，结构会漂。故本批改用**精简包**：固定 10 个文件、单一模板、单一数据源
（`evals/scripts/data/batch2.yaml`），新增州只增加数据行，不增加结构。

**新增辖区（coverage: basic）**
NC / SC / AL / OK / IA / MS / DE / NV / MD / CO —— 注册表 51 个辖区变为 9 full + 10 basic + 32 none。

选这 10 个是因为结构互异，能覆盖真实咨询里最容易踩的四种地方层：
- CO：home-rule 城市**自征自缴**销售税（SUTS 分两条线）
- MD：州个税之外另有**县/市地方所得税**（local_layer: county_income）
- NV：**无州个税**，但有 Commerce Tax（总收入）与 Modified Business Tax（工资）
- DE：**无消费者销售税**，改对营业总收入征 Gross Receipts Tax（由卖方承担）
- AL：Business Privilege Tax + ONE SPOT 统一申报地方销售税
- NC：Company Income 与 Franchise 并存 + Privilege License Tax
- SC / OK / IA / MS：地方销售税的不同征收口径（选民批准 / 县市叠加 / local option / 市县级）

**机制新增**
- `evals/scripts/gen_batch_pack.py`：从 `data/batch2.yaml` 生成 10 文件精简包 + 用例文件；
  目录已存在时默认拒绝写入（不动既有 9 个标准包）。
- `evals/scripts/data/batch2.yaml`：本批唯一数据源，含每州 `numbers`（只进 facts.md）与 `unverified`
  （落成 tier D 待核实）。
- `state-pack-template.md` 新增第 5 节两档包型规格（标准包 17 主题 / 精简包 9 主题 + 目录）与四条硬约束。

**事实口径**
- 全部断言分 A（官方页面直述）/ B（官方页面可推断）/ D（待核实）；本轮真正打开过的官方页面
  记在每州 `sources.md` 的"本次实际命中"。
- 主题文件**不写任何数值**：`scan_hardcoded.py` 扫描 277 个文件命中 0 处。
- 未取得页面的断言一律 D 类（例：MD 县/市地方所得税的官方页面本轮 404、若干州务卿站点 403），
  回答时只能以"仍需核实"出现。

**机检结果**：catalog 613 行、专题级 104（新增 50 条，每州 5 条各占一个独占文件）；
staleness 304 文件全绿；validate_output 自测通过。
