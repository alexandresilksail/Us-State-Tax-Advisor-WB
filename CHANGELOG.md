# Changelog

## 1.0.0 — 2026-12-24

首个可发布版本。核心变化：名片从「事实卡」收缩为「可被机器证明的官方入口目录」。

### 新增

- `references/states/<ST>.yaml`（51 个辖区）：schema 1 名片，只含
  `official_domains`、三个机关入口、可选主题入口、`extensions`、`deep`。
- `tools/verify_cards.py`：按 `schema_version` 分派规则（`RULES = {1: ...}`），
  schema 1 名片出现 `facts` 即报错；校验机关名（≤10 词、无句号、非片段）、
  anchor 与 name 完全一致且出现在页面 title/h1、主题 anchor 为标题级文字且含主题名、
  URL 归属官方域名且 HTTP 200、日期合法、无数值符号。
- `tools/new_card.py`：生成 schema 1 空白名片，不预置任何事实。
- `tools/build_skill.py`：发布门禁，任一名片不合格或存在 BLOCKED 即拒绝打包，
  包内禁止出现 `tools/`、`archive/`、`evals/`、`docs/`。
- `docs/ROADMAP.md`、`docs/V2-SPEC.md`、`VERSION`、本文件。

### 变更

- SKILL.md：新增「名片不含个税、销售税、SST、便利规则等结构判断，一律现场检索」与
  「名片是路由，不是答案」两条约束；删除全部对已移除字段的引用。
- `references/topic-map.md`：改为「主题 → 名片入口键 → 检索关键词」，
  覆盖个税、销售与使用税、企业税种清单、雇主预扣、房产、遗产、转让、特殊税、
  许可、实体注册十类主题。
- `references/interstate.yaml`：加 `schema_version: 1`，只保留 `pairs`，
  两端证明由 `verify_cards.py` 复核。

### 移除

- 名片中的 `facts` 块（个税状态、销售税状态、否定性判断、地方层、便利规则、SST），
  以及 `extra_agencies`。
- `evals/blocked.md` 中 V5 阶段的 22 项 BLOCKED 记录。

### 迁移

- V5 的 51 份 facts 原文移入 `archive/v5-facts-draft/`，
  标注「未经证明，不得直接复用」，仅作 V2.0 研究线索。

### 已知限制

- 名片不含任何会过期的事实：所有结论必须在回答时现场检索官方页面。
- SST 成员资格、便利规则、互惠覆盖范围属 V2.0 范围，V1.0 只提供入口。
