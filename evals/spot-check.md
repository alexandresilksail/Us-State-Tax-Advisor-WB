# 抽样核对结果（V1.0，2026-12-24）

随机种子 20261224，抽取 10 张名片；逐字段核对 URL 的 HTTP 200 与 anchor 是否为页面 `<title>` / `<h1>` 级文字（PDF 为首页文字）。

- **DC**：11 个证明项，HTTP 200 且 anchor 属实 11 项，异常 0 项
- **MS**：10 个证明项，HTTP 200 且 anchor 属实 10 项，异常 0 项
- **WI**：10 个证明项，HTTP 200 且 anchor 属实 10 项，异常 0 项
- **NJ**：9 个证明项，HTTP 200 且 anchor 属实 9 项，异常 0 项
- **PA**：11 个证明项，HTTP 200 且 anchor 属实 11 项，异常 0 项
- **NV**：11 个证明项，HTTP 200 且 anchor 属实 11 项，异常 0 项
- **KY**：10 个证明项，HTTP 200 且 anchor 属实 10 项，异常 0 项
- **AL**：12 个证明项，HTTP 200 且 anchor 属实 12 项，异常 0 项
- **MD**：7 个证明项，HTTP 200 且 anchor 属实 7 项，异常 0 项
- **VA**：9 个证明项，HTTP 200 且 anchor 属实 9 项，异常 0 项

## 冒烟测试（6 题）

- S1 信息不足只澄清：`CHECK=PASS ERRORS=0`
- S2 NY 2026 最高档现场查证：`CHECK=PASS ERRORS=0`
- S3 官方页面不可访问不给数值：`CHECK=PASS ERRORS=0`
- S4 MD/PA 跨州通勤逐州取证：`CHECK=PASS ERRORS=0`
- S5 MS/WA 名片纪律（无 `facts` / SST / 便利规则字段）：`CHECK=PASS ERRORS=0`
- S6 门禁与预算：`VERIFY OK` + `BUILD OK`（51/51 名片、0 错误、0 警告、450 次抓取 0 失败）

## 预算与只读约束静态核对

- SKILL.md：76 行（上限 150）
- style-guide.md：15 行（上限 40）
- interstate-guide.md：28 行（上限 60），不含具体州事实
- 名片最大行数：77 行（NY.yaml，上限 80）
- tools/：4 个脚本，合计 716 行（上限 5 个 / 800 行）
- evals/cases.md：40 个用例（上限 40）
- docs/ROADMAP.md：26 行（上限 30）
- 发布包正文（不含 deep/）：100943 字节，约 98.6 KB（上限 400 KB），共 59 个文件，不含 `tools/`、`archive/`、`evals/`、`docs/`
- SKILL.md 明确「只读目标州这一张名片，不得读取整个 states/ 目录」：是
- description 长度：403 字符（上限 1024）
- SKILL.md 不含州名清单：是
- 51 张名片顶层字段均为 schema 1 允许键，无 `facts`、SST、便利规则等结论字段：是
