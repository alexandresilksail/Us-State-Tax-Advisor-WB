# 抽样核对结果（2026-12-24）

随机种子 20261224，抽取 10 张名片；逐字段核对 URL 的 HTTP 200 与 anchor 是否真实出现在官方页面正文中。

- **DC**：14 个证明项，HTTP 200 且 anchor 属实 14 项，异常 0 项
- **MS**：11 个证明项，HTTP 200 且 anchor 属实 11 项，异常 0 项
- **WI**：13 个证明项，HTTP 200 且 anchor 属实 13 项，异常 0 项
- **NJ**：14 个证明项，HTTP 200 且 anchor 属实 14 项，异常 0 项
- **PA**：14 个证明项，HTTP 200 且 anchor 属实 14 项，异常 0 项
- **NV**：14 个证明项，HTTP 200 且 anchor 属实 14 项，异常 0 项
- **KY**：14 个证明项，HTTP 200 且 anchor 属实 14 项，异常 0 项
- **AL**：13 个证明项，HTTP 200 且 anchor 属实 13 项，异常 0 项
- **MD**：13 个证明项，HTTP 200 且 anchor 属实 13 项，异常 0 项
- **VA**：12 个证明项，HTTP 200 且 anchor 属实 12 项，异常 0 项

## 预算与只读约束静态核对

- SKILL.md：73 行（上限 150）
- style-guide.md：15 行（上限 40）
- interstate-guide.md：28 行（上限 60）
- 名片最大行数：24 行（上限 80）
- tools/：4 个脚本，合计 606 行（上限 5 个 / 800 行）
- evals/cases.md：36 个用例（上限 40）
- 发布包正文（不含 deep/）：129899 字节，约 126.9 KB（上限 400 KB）
- SKILL.md 明确「只读目标州这一张名片，不得读取整个 states/ 目录」：是
- description 长度：403 字符（上限 1024）
- SKILL.md 不含州名清单：是
- interstate-guide.md 不含具体州事实：是
