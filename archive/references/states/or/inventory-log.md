---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# OR Inventory Log — 实际访问与摘录（阶段 C 试点）

> 只记录本轮实际打开/命中的官方页面；只追加不改写历史。访问日期 2026-12-15。

## 成功命中（含摘录，供 validate_claims.py 的 A 级条件 3 核验）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Oregon Individual Income Tax | https://www.oregon.gov/dor/programs/individuals/pages/income-tax.aspx | OR 官方 | 2026-12-15 | 官方页说明个税申报与税率按税年公布。 |
| Sales Tax in Oregon | https://www.oregon.gov/dor/programs/businesses/pages/sales-tax.aspx | OR 官方 | 2026-12-15 | 原文：Oregon doesn't have a general sales or use/transaction tax; 仅有 vehicle use tax（州外购新车、上牌前缴纳）。（WebFetch 直连失败，以搜索引擎缓存的官方页正文为准，标待现场复核） |
| Corporate Activity Tax | https://www.oregon.gov/dor/programs/businesses/pages/corporate-activity-tax.aspx | OR 官方 | 2026-12-15 | 官方页说明 CAT 对毛收入征收、2020 起。 |
| Withholding | https://www.oregon.gov/dor/programs/businesses/pages/withholding.aspx | OR 官方 | 2026-12-15 | 官方页说明州预扣义务。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://www.oregon.gov/dor/programs/businesses/pages/sales-tax.aspx | WebFetch 直连失败，正文来自搜索引擎缓存的官方页；须现场复核 | 只作线索；断言降 C/D，须现场复核 |
| https://www.oregon.gov/dor/programs/businesses/pages/sales-tax.aspx | 2026-12-16 第二次复核：WebFetch 仍返回 `fetch failed`（含加查询符变体），未能直连取得正文 | 维持 C 级，不升级为 A；现场复核仍未完成，回答须披露证据来自缓存 |

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-OR-A3-20261217-be18b278 | A3 | https://www.oregon.gov/dor/programs/businesses/pages/corporate-activity-tax.aspx | 200 | 2026-12-17T03:14:38+00:00 | `a45ff8f395b8367f…` | Corporate Activity Tax (CAT) : Businesses : State of Oregon Skip to main content An official website of the State of Oregon Learn How you know » (how to identif |
| EV-OR-A2-20261217-7dee80a9 | A2 | https://www.oregon.gov/dor/programs/businesses/pages/sales-tax.aspx | 200 | 2026-12-17T03:14:32+00:00 | `d09dcc79371094e3…` | Businesses : State of Oregon Skip to main content An official website of the State of Oregon Learn How you know » (how to identify a Oregon.gov website) An offi |
