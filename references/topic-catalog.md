# Topic Catalog — 主题总索引（非规则本身）

本文件是 Skill 的**全局主题索引**，只保留：三档状态定义、机检说明、各州分区链接与统计。各州的完整主题表格在 `catalogs/<state>.md`，按辖区分区，避免单表膨胀到不可维护（外推 51 辖区约 1 万行）。

## 州分区索引

| 辖区 | 分区文件 | 主题数 | 专题级 | 导航级 | 状态 |
|---|---|---|---|---|---|
| 纽约州（NY，含 NYC / Yonkers 地方层） | `catalogs/ny.md` | 200 | 47 | 153 | 已建分区 |
| 加利福尼亚州（CA，地方层 = district tax / 县房产税 / 执照） | `catalogs/ca.md` | 72 | 10 | 62 | 已建分区（2026-12-11） |
| 德克萨斯州（TX，无州个税 / franchise tax on margin；Comptroller 征收） | `catalogs/tx.md` | 57 | 15 | 42 | 已建分区（2026-12-11） |
| 佛罗里达州（FL，无州个税 / reemployment tax 归 DOR / corporate income tax） | `catalogs/fl.md` | 57 | 14 | 43 | 已建分区（2026-12-11） |
| 华盛顿州（WA，无州个税但有 B&O / capital gains / 州遗产税 / WA Cares） | `catalogs/wa.md` | 61 | 21 | 40 | 已建分区（2026-12-11） |
| 伊利诺伊州（IL，有州个税与州遗产税 / UI 归 IDES / 芝加哥 home-rule 地方税） | `catalogs/il.md` | 42 | 16 | 26 | 已建分区（2026-12-11） |
| 马萨诸塞州（MA，有州个税含 surtax / 州遗产税 / DUA-DIA-PFML 分立） | `catalogs/ma.md` | 41 | 16 | 25 | 已建分区（2026-12-11） |
| 新泽西州（NJ，GIT + Convenience of Employer / Inheritance Tax，Estate Tax 已取消 / PA-NJ reciprocal） | `catalogs/nj.md` | 40 | 16 | 24 | 已建分区（2026-12-11） |
| 宾夕法尼亚州（PA，flat PIT + Inheritance/Estate + CNIT 递减表 / 地方 earned income tax） | `catalogs/pa.md` | 37 | 13 | 24 | 已建分区（2026-12-11） |
| 其他 42 州 / DC | — | — | — | — | 未建（仅 `state-pack-template.md` 扩展骨架，不生成内容） |
| **合计（9 辖区）** | — | **607** | **168** | **439** | 机检 168/168 通过 |

新增州时：按 `state-pack-template.md` 建 `catalogs/<state>.md`，并在此表登记一行；**未登记的州不得套用他州规则**。

## 覆盖状态三档（可机检定义，脚本 `evals/validate_catalog.py`）

脚本遍历 `catalogs/*.md`，逐行解析表格，对每个 `专题级` 主题验证以下客观条件：

- `专题级` — 对应 `<state>/*.md` 文件存在，且该文件同时满足：(a) ≥2 个经实际打开验证的深链（按试点结论，原 ≥3 降为 ≥2）；(b) 含"已知易错点"与"第二来源 / 交叉核对"两个小节；(c) 该主题在文件中有**多词实质覆盖**（主题核心词命中分 ≥2，即不只是露出一次关键词）。四项由脚本对每行自动判定，全部通过才可标专题级。
- `导航级` — 不满足上述任一条件：仅在目录或文件中作为关键词 / 入口露出，或文件无够量深链 / 无易错点 / 无第二来源。回答中须说明"该主题仅提供检索指引 / only research guidance is provided"。
- `未覆盖` — 已知缺口，尚无专门文件与深链；按通用流程检索，回答末尾标注"该主题不在已建 catalog 内，建议后续补充"。

**机检验收**：运行 `python evals/validate_catalog.py`，它遍历所有 `catalogs/*.md`，从每行的"文件"列推导所属州目录（如 `ny/xxx.md` → `references/ny/`），对每个 `专题级` 主题验证 a/b/c 条件并打印 PASS/FAIL 与证据（链接数、易错点、第二来源、关键词命中分）。有任何 FAIL 即退出码 1，须把该行降为 `导航级` 后再交付。判据刻意不依赖"独立 ### 小节"——现有州主题文件为文件级组织，深链集中在文件末的统一小节，按小节判定会误杀有实质内容的主题。

**目录外主题**：不拒绝，走通用流程，回答末尾标注"该主题不在已建 catalog 内，建议后续补充"。

## 完成检查表（各州分区共用）

见 `state-pack-template.md`。核心：分区文件存在且登记 → 主题文件齐备（基础 16 + 按 profile 选地方层文件）→ 无写死税率/门槛/截止日/表格号 → 跨州隔离通过 → `evals/<state>-test-cases.md` 建立 → 机检通过。

---

## 机检与重评历史（NY 分区）

- 2026-12-09：原 172 条重评为 200 条（专题级 47 / 导航级 153），新增 25 条，LLCTA 与联邦 BOI 拆分为两个独立主题。详见 `catalogs/ny.md` 文末"本次重评记录"。
- 2026-12-11：按可机检定义用 `evals/validate_catalog.py` 对 47 条 `专题级` 逐行自动验证，**47/47 通过，0 条需降级**。三档定义由主观改为可脚本复跑的客观判据。
- 2026-12-11：catalog 由单表改为全局索引 + 每州分区；NY 表格原样迁入 `catalogs/ny.md`，脚本改为遍历分区。深链判据由 ≥3 调整为 ≥2（加州试点实测官方页面失败率约 45%）。
- 2026-12-11：按"分批做完整核验包"新增 TX / FL / WA 三州。每州 19 文件（profile + 16 基础主题 + local-overview + sources + inventory-log）、catalog 分区、`evals/<state>-test-cases.md`（TX 32 / FL 34 / WA 33 条）。三州核心州情（无州个税、TX franchise tax、FL reemployment tax 归 DOR、WA B&O + capital gains + 州遗产税 + WA Cares + UCP 归 DOR）均经官方来源核实；推测性 URL 已替换为已命中深链并记入各州 inventory-log。机检遍历 5 分区，107/107 专题级全部通过。覆盖辖区达 5（NY/CA/TX/FL/WA），其余 46 州 + DC 仍走"不套用 + 指向官方机关 + 通用流程"。
- 2026-12-11：第二批新增 IL / MA / NJ / PA 四州。每州 19 文件 + catalog 分区 + `evals/<state>-test-cases.md`（IL 34 / MA 34 / NJ 34 / PA 34 条）。四州核心州情均经官方来源核实：IL 有州个税与州遗产税、UI 归 IDES、芝加哥 home-rule 地方税；MA 有州个税含 4% surtax、州遗产税、DUA/DIA/PFML 分立；NJ 有 GIT + Convenience of the Employer + Inheritance Tax（Estate Tax 2018 起取消）+ PA-NJ reciprocal；PA 有 flat PIT + Inheritance/Estate + CNIT 递减表 + Act 45 脱钩 + 地方 earned income tax（Act 32）+ Philly/Allegheny 地方销售税。地方层均为 `local-surcharge-only`（无 NYC 式城市所得税）。机检遍历 9 分区，168/168 专题级全部通过；四州 isolation_terms 正确加载 12 项 NY 专属词，跨州域名污染为 0。覆盖辖区达 9，其余 42 州 + DC 仍未建。
