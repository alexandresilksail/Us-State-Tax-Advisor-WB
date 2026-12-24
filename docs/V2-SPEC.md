# V2-SPEC — 结构化事实层规范（规划稿）

> 说明：本文件为 V1.0 执行指令所指「第三部分」的 V2.0 范围规范。
> 若你手上有该部分的原文，以原文为准替换本文件；本稿按 V1.0 指令中
> 「归入 V2.0」的字段与证据要求整理，供 V2.0 开工时对齐。
> **V1.0 不实现本规范的任何内容**，发布包内不含 V2 字段。

## 1. 目标

在 V1.0 的"官方入口目录"之上恢复一层**结构化事实**：让模型能先读到经过证明的
结构性判断（有没有某税、属于哪一档、便利规则是哪一种），把"现场检索"的成本
从每次回答降到只在必要时执行。

## 2. 名片新增字段（`schema_version: 2`）

```yaml
schema_version: 2
facts:
  income_tax:        {value: <枚举>, url: <具体页面>, anchor: <原文短语>, checked: <日期>, negative: false, reviewed: <日期|空>}
  sales_tax:         {value: <枚举>, url: , anchor: , checked: , negative: , reviewed: }
  local_layer:       {value: <枚举或种类清单>, url: , anchor: , checked: , negative: , reviewed: }
  convenience_rule:  {value: <枚举>, url: , anchor: , checked: , negative: , reviewed: }
  sst:               {value: <枚举>, url: , anchor: , checked: }
```

V1.0 的 `agencies`、`topics`、`official_domains`、`extensions`、`deep` 原样保留。

## 3. 证据要求

- 每条事实必须能复现：具体页面 URL（不接受首页）、页面上实际出现的原文短语
  `anchor`（≤15 词）、抓取日期 `checked`。
- `anchor` 必须是页面正文中的原句片段，不得改写、不得拼接、不得来自搜索摘要。
- 否定性判断（`value` 表示"没有"）必须：① 指向官方**清单页**而非介绍页；
  ② 带 `negative: true`；③ 带 `reviewed: <人工复核日期>`。
- 枚举值必须由证据直接支撑或由官方前提直接推出（B 级）；
  A 级为页面直接陈述，B 级为可由官方前提直接推出。
- 任何无法取得证明的必填项走 BLOCKED 协议（见第 5 节），不得填 `unknown`。

## 4. 互惠与跨州

- `references/interstate.yaml` 保持 `schema_version: 1` 与 `pairs` 结构，
  每个互惠对两端各自带官方证明 URL + anchor + 日期。
- 便利规则状态与 SST 状态只存在各州名片的 `facts` 里，不在跨州文件重复，
  避免两处不一致。

## 5. BLOCKED 协议

- 穷尽官方来源仍无法证明时：至少尝试 3 个不同官方 URL 或访问途径
  （官方替代主机名、官方 PDF、立法机关页面等），把每次尝试的 URL、HTTP 状态与
  失败原因写入 `evals/blocked.md`。
- 该项标记 BLOCKED，其余字段与辖区继续；不得删除必填项、不得用第三方或记忆补全。
- 存在 BLOCKED 时 `build_skill.py` 拒绝打包，由用户决定下一步。

## 6. 工具（V2.0 范围内新增，不进发布包）

- `record_evidence.py`：抓取官方页面、抽取摘录、写入证据清单（HTTP 状态、URL、
  时间戳、正文哈希、摘录），拒绝首页、拒绝锚点不符、拒绝无清单页的否定性断言。
- `verify_evidence.py` / `audit_evidence.py`：复核证据清单与名片事实的一致性。
- `derive_coverage.py`：由证据推导覆盖档位（basic = 机关 3/3 + 主题 ≥3 + 事实项齐备）。
- `validate_traceability.py` / `validate_interstate.py`：句级溯源与跨州完整性。

## 7. 预算

沿用 V1.0 预算并单独计列 V2 工具：脚本总数 ≤8、合计 ≤1200 行；证据清单与生成数据
留在仓库内，不进入发布包。

## 8. 不做的事

- 不使用记忆、第三方来源或搜索引擎摘要作为证据。
- 不在名片或 SKILL.md 中写税率、金额、门槛、日期、表格号。
- 不为通过校验而改字段、放宽 anchor 要求或修改门槛。
- 不把证据清单、迁移脚本或生成数据放进发布包。
