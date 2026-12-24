# US State Tax Advisor — WorkBuddy Skill

面向跨境/跨州经营与个人申报场景的美国州税与企业合规助手。**以官方来源为准、按税年现查、按辖区隔离**是三条硬约束。

> 一般性信息，不构成法律或税务意见，不建立执业关系。

## 快速上手

1. 先读 `references/jurisdictions.yaml`（唯一注册表）确认问题涉及的辖区及其 `coverage` 档。
2. `full` → 走完整流程；`basic` → 走完整流程并披露深度有限；`none` → 只做澄清 + 指路，不给实质结论。
3. 读该州 `references/states/<st>/catalog.md` 定位主题文件，再读 `profile.md` / 主题文件 / `facts.md`。
4. 走四步流程（Intake → Research → Answer 七段 → Risk），规则见 `SKILL.md`。
5. 交付前跑机检（见下）。

## 目录结构

```
SKILL.md                      入口：scope gate、四步流程、隔离与时效规则
README.md                     本文件
references/
  jurisdictions.yaml          唯一辖区注册表（51 个辖区：9 个 full、10 个 basic、32 个 none）
  shared/                     跨辖区共享层
    intake-checklists.md      分主题澄清清单
    answer-template.md        七段回答骨架
    source-policy.md          来源分级与引用格式
    verification-protocol.md  强制交叉核验规则（A/B/C/D 分级）
    style-guide.md            语言与幽默规则
    serious-keywords.txt      严肃模式关键词（与校验脚本共用）
    topic-map.md              主题 → 机关 → 常见表格
    state-pack-template.md    新增州包的规范与完成清单
  federal/agencies.md         联邦机关白名单与入口
  interstate/                 跨州层（跨州事实只在这里定义一次）
    reciprocity.md            互惠协定（含 NJ–PA）
    credits-other-state.md    他州税收抵免框架
    remote-work-sourcing.md   远程办公来源认定与双重征税风险
    sales-tax-nexus-common.md Wayfair / SST / 市场代收代缴
    apportionment.md          分摊与来源规则
  states/<st>/                州包（9 个）
    catalog.md                主题分区索引（专题级 / 导航级）
    profile.md                州情配置（YAML 块供脚本读取）
    overview.md               总览
    facts.md                  **断言清单：唯一允许固化数值的地方**
    sources.md                官方域名白名单与入口
    inventory-log.md          实际打开过的页面（证据，只追加）
    verification-notes.md     待核实项与官方口径冲突
    <topic>.md                分主题文件
  archive/                    历史存档（含 changelog）
evals/
  states/<st>-test-cases.md   19 州评测用例（9 标准包 + 10 精简包）
  regression-cases.md         历史错误的回归检验（阶段 1 修正）
  humor-cases.md              幽默位置、禁区、严肃归零
  generated/                  跨州生成用例（脚本产出，勿手改）
  scripts/                    校验与生成脚本
  BLIND_REVIEW.md             人工盲审流程
```

## 覆盖范围

以 `references/jurisdictions.yaml` 为准，不在本文件复述。三档定义：

| coverage | 含义 |
|---|---|
| `full` | 完整州包，可走完整流程给实质结论 |
| `basic` | 有州包但深度有限，回答须披露 |
| `none` | 只登记机关、官方域名与 `local_layer`，**无任何规则内容**；回答只做澄清与指路 |

注册表里 32 个 `none` 辖区是**有意留空**，不是缺漏：它们是可扩展位，扩展顺序见 `state-pack-template.md`。
`basic` 档为**精简包**（10 个文件/州），`full` 档为**标准包**（17 个主题文件），两档模板见同一文件。

## 机检脚本

```bash
cd <skill 根目录>

python evals/scripts/validate_catalog.py            # catalog 标签机检 v3（--apply 同步标签并写审计）
python evals/scripts/check_staleness.py             # review_by 过期 / 缺 frontmatter / 日期错配
python evals/scripts/scan_hardcoded.py              # 主题文件里的写死数值扫描
python evals/scripts/validate_output.py --self-test # 校验器自测（7 个夹具）
python evals/scripts/validate_output.py answer.md --state NY
```

`validate_output.py` 的隔离检查是**正向来源溯源**：`--state X` 时，答案引用的域名必须属 X 的 `official_domains`、联邦白名单或 interstate 层的非州属来源；跨州回答用 `--state X,Y` 显式声明双侧。

## 三条不可让渡的规则

1. **A 州的规则永远不能当作 B 州的规则。** 跨州结论写在 `interstate/`，各州包只引用。
2. **数值不写死在主题文件里。** 只允许在 `facts.md`（带来源、tier、核验日、复核日）与 `inventory-log.md`（访问证据）出现。
3. **查不到就说查不到。** 官方源打不开时只给澄清问题与核实清单，不给数字，置信度一律 `低/未核实`。

## 新增一个辖区

顺序固定：注册表登记 → `scaffold_state.py` 建骨架 → 写内容 → 建 `facts.md` → 跑三个脚本 → 定 `coverage` 档。**先登记再建包**，不要反过来。

## 维护

- 改规则 → 同时改该州 `facts.md` 与 `last_verified`。
- `inventory-log.md` 只追加，不改写历史。
- 不为了过机检而堆链接、堆关键词；机检不过先怀疑内容。
