# NY Profile — 纽约州州情配置

> 本文件由 `state-pack-template.md` 第 0 节规范定义，供机检脚本读取。本阶段只填试点已验证内容。

```yaml
state: NY
state_name: New York
local_layer_type: city-income-tax
state_specific_laws: [LLCTA]          # 纽约州 LLC Transparency Act，仅 NY 有，绝不迁移他州
file_variants:
  local_layer: local-nyc.md            # city-income-tax → local-<city>.md
isolation_terms: [NYC, Yonkers, MCTMT, PTET, GCT, UBT, mansion tax, RPTT, convenience of employer]
```

## 说明

- `isolation_terms` 是"非 NY 回答禁止出现的纽约专属词"，供 `evals/validate_output.py --state NY` 读取；原脚本中硬编码的 `NY_TERMS` 已迁至此。
- `state_specific_laws: [LLCTA]` 表示 LLCTA 是纽约州专属法；任何非 NY 州包都不得出现 LLCTA，只保留联邦 BOI（联邦层）。
- `local_layer_type: city-income-tax` 对应地方层文件 `local-nyc.md`（NYC / Yonkers 城市所得税与企业税层）。
