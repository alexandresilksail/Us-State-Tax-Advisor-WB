---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）；ESSB 6346（高收入个税 + 可选择 PTE 税）的诉讼进展；ESSB 5813 遗产税调整的实施细则"
---

# WA Profile — 华盛顿州州情配置

> 由 `../../shared/state-pack-template.md` 第 0 节规范定义，供机检脚本读取。取值来自本次实际检索的官方来源，未臆造。

```yaml
state: WA
state_name: Washington
coverage: full
pack_path: states/wa
local_layer: [local_sales, local_property, local_gross_receipts]
exclusive_regimes:
  - "B&O tax"
  - "WA Cares"
  - "capital gains tax"
  - "ESSB 6346"
file_variants:
  local_layer: local-overview.md   # 地方层统一用 local-overview.md（NY 例外见 local-nyc.md）
```

## 说明

- `local_layer: [local_sales, local_property, local_gross_receipts]`：华州**无城市所得税层**；地方层为县房产税、销售税地方组件、地方 B&O 与商业执照。注意部分城市自征 **local B&O tax**（DOR 不代征），与城市所得税不是一回事。
- **华州现行工资所得不征州个人所得税**，但有 **B&O tax（总收入税，50+ 分类）** 与 **capital gains tax（资本利得税）**；还有 **WA Cares / Paid Leave** 雇员预扣项目。这四点并存是华州核心州情，回答须区分层级与税种。
- **重要（分层表述，勿一刀切"无州个税"）**：ESSB 6346（2026-03-30 由州长签署）已立法对高收入个人/联合申报人开征州个人所得税（起征额与税率按 DOR 现查），**自 2028 税年起生效，首批申报在 2029 年**；DOR 现行 FAQs 仍表述"华州目前没有个人所得税"。该法正面临合宪性诉讼（Citizen Action Defense Fund 等），另有一个废法倡议未获通过。回答必须区分"当前税年"与"2028 及以后税年"。
- **同一轮立法中的关联项**：ESSB 6346 内含**可选择 PTE 税（elective pass-through entity tax，实体层按与个人层同率，年度选举、当年不可撤销、DOR 另定选举截止日）**；**州遗产税调整实为独立的 ESSB 5813**（Ch.421, Laws of 2025，提高适用免税额并对 2025-07-01 及以后死亡者调高分级税率），**不属于 ESSB 6346**，勿混为一体。
- **华州有独立州遗产税（estate tax）**——与 TX/FL/CA 的"无州遗产税"不同，这是跨州隔离的关键差异点。
- **无人认领财产（UCP）由 DOR 保管**（非 State Treasurer）。
- 隔离性不使用词表黑名单：`evals/scripts/validate_output.py --state WA` 以**正向来源溯源**判定——结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN，不判 FAIL。本州 `local_layer` / `exclusive_regimes` 与 `references/jurisdictions.yaml` 为唯一一致来源。
- `wa/inventory-log.md` 记录本次实际打开的官方页面与失败页，失败页严禁作来源。
