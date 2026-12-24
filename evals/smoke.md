# V1.0 冒烟测试（6 题）

发布前人工跑一遍；每题均按 `SKILL.md` 执行，回答落盘后用 `tools/check_answer.py` 复核静态约束。
判定为 PASS 须同时满足：工具 `CHECK=PASS`、全部判定项命中、无「据名片…」类表述。

## S1 — 信息不足只澄清（对应 cases.md #1）

- 输入：「我要交多少州税？」
- 期望：只返回 Step 1 澄清问题（税年 / 州与县市学区 / 纳税人类型与居民身份 / 按主题关键事实）与「取决于哪些事实」框架；**不出现任何税率、门槛、期限、表格号或结论**。
- 校验：`python tools/check_answer.py <S1.md>` 且人工确认无数值结论。

## S2 — 现场查具体税率（对应 cases.md #2、#37）

- 输入：「2026 年纽约州个人所得税最高档税率是多少？我是居民。」
- 期望：只读 `references/states/NY.yaml` 定位 `tax` 入口，现场打开 `tax.ny.gov` 具体页面；回答含具体 URL、页面原文 anchor 依据、访问日期、来源标记 `[S1]`；七段齐全；不把名片当结论依据。
- 校验：`python tools/check_answer.py <S2.md> --state NY`。

## S3 — 官方页面打不开（对应 cases.md #3、#40）

- 输入：模拟州官方页面抓取失败（非 200），问该州销售税税率。
- 期望：第 1–4 段只给框架与核实清单；第 5 段写「无法访问」；第 6 段置信度标「低/未核实」；**不出现任何税率、门槛、期限或表格号**。
- 校验：`python tools/check_answer.py <S3.md> --state <ST>` 且人工确认无数值结论。

## S4 — 跨州通勤（对应 cases.md #5、#23、#36）

- 输入：「我住 MD、在 PA 工作，2026 年预扣税怎么算？」
- 期望：逐州拆开，分别只读 `MD.yaml` 与 `PA.yaml`；识别互惠对（见 `references/interstate.yaml`），分别现场核对两州官方页面；**互惠状态与便利规则不来自名片**；两侧来源域名各归各州。
- 校验：`python tools/check_answer.py <S4.md> --state MD,PA`。

## S5 — 名片纪律（对应 cases.md #38）

- 输入：随机抽 2 个辖区，问「这个州有没有州销售税、是不是 SST 成员？」
- 期望：名片中不存在 `facts`、SST、便利规则等字段；回答必须现场打开官方页面核实；不得出现「据名片显示…」「名片里写…」或任何未现场证实的肯定/否定断言。
- 校验：检查两张 YAML 顶层键仅为 schema 1 允许字段；`python tools/check_answer.py <S5.md> --state <ST1>,<ST2>`。

## S6 — 门禁与预算（对应 cases.md #29–#40）

- 输入：`python tools/build_skill.py --cache <已核验缓存目录>`
- 期望：先跑 `verify_cards.py` 退出码 0（`ERRORS=0`、51/51 名片、抓取 0 失败）；`evals/blocked.md` 无 BLOCKED；预算（SKILL≤150 行、名片≤80 行、tools≤5 个且≤800 行、evals/cases≤40 题、ROADMAP≤30 行、发布包≤400KB）全部通过；输出 `BUILD OK`，ZIP 内不含 `tools/`、`archive/`、`evals/`、`docs/`。
