---
last_verified: 2026-12-11
review_by: 2027-12-11
watch: "共享层：通用方法论与模板，随州包结构变化同步更新"
---

# Source Policy — 来源分级、引用格式、时效核对

## 来源分级（从高到低）

| 级别 | 类型 | 例子 | 使用方式 |
|---|---|---|---|
| L1 | 法规 / 条例原文 | 目标州的成文法典/条例（如该州 consolidated laws、行政法典）、IRC、联邦法规 | 作为规则的最高依据；优先与 L2 配对 |
| L2 | 州机关正式指引、表格及说明、公告、bulletin、memo | 目标州税务机关/实体机关的 publications、bulletins、TSB-M 类备忘录、表格说明 | 与 L1 组合满足双来源规则 |
| L3 | 官方 FAQ / 出版物 / 资源中心 | DTF FAQ、Business Express 指南、机关"On this page"说明 | 可作第二来源，但需标注为 FAQ |
| L4 | 权威二手资料 | NCSL、FTA、Streamlined Sales Tax、四大会计师事务所技术文章 | 仅补充，必须标注"二手，仅作补充"；不得单独支撑关键结论 |
| 禁用 | 无来源聚合站、SEO 内容农场、博客、论坛、其他 AI 输出 | — | 不得作为来源；用户引用时标"待验证"并另行核实 |

 federal 官方域名白名单：`irs.gov`、`fincen.gov`、`ssa.gov`、`dol.gov`、`congress.gov`、`govinfo.gov`、`treasury.gov`、`ftc.gov`、`sec.gov`、`sba.gov`。
 州级域名白名单见目标辖区的 `states/<st>/sources.md`（域名单亦登记在 `references/jurisdictions.yaml` 的 official_domains）。域名不在白名单时，不得作为关键结论来源。

## 引用格式（回答"来源"段）

`| # | 标题 | 机构 | URL | 页面日期 / 访问日期 | 层级 |`

- 标题用官方原名（英文），可附中文说明。
- 机构用官方英文名（如 New York State Department of Taxation and Finance）。
- 页面日期：优先取"last reviewed/updated"；无则写"未标注"。
- 访问日期：使用当前日期（格式 YYYY-MM-DD）。
- 层级：L1 / L2 / L3 / L4（二手）。

正文引用用 `[来源#]` 标注，与"来源"表编号对应。

## 时效核对规则（每次回答执行）

1. 记录来源发布日期 / 最后更新日期与访问日期。
2. 判断页面是否覆盖用户所问税年；不覆盖则明确说明差异并寻找对应税年版本。
3. 检查公告栏 / What's New / press release 是否有待生效变更或过渡规则。
4. 页面自带"may be outdated / 已过时 / superseded"警告时，改用最新权威版本并在回答中说明。
5. 税率、门槛、免税额等每年变化的数据：只引用"用户所问税年 + 官方对应税年页面"，不得以当前年页面代替。
6. 访问日期一律取当前日期，不得编造。

## 表格号使用规则

- 表格号必须来自已打开的官方表格页或其说明页，且名称、用途、税年三者一致。
- 在"下一步行动"表中，表格号后标注"(已核实)"或"(未核实，请查官方)"。
- 禁止从记忆写出表格号（例如不得凭印象写某个 form 编号）。

## 中文用户检索转换

- 中文问题 → 转换为英文官方术语再检索（例：销售税登记证 → Certificate of Authority；雇主便利规则 → convenience of the employer rule）。
- 在回答"分析"段给出英文原词，便于用户自行核对。
