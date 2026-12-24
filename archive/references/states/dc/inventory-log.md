---
last_verified: "2026-12-15"
review_by: "2027-06-15"
watch: "实际打开过的官方页面清单及其摘录；失败/未取得正文的页须明示"
---

# DC Inventory Log — 实际访问与摘录（阶段 C 试点）

> 只记录本轮实际打开/命中的官方页面；只追加不改写历史。访问日期 2026-12-15。

## 成功命中（含摘录，供 validate_claims.py 的 A 级条件 3 核验）

| 页面 | URL | 机关 | 访问日 | 摘录 / 证据 |
|---|---|---|---|---|
| Individual Income Tax Filing | https://otr.cfo.dc.gov/book/individual-income-tax-filing | DC 官方 | 2026-12-15 | 原文：必须申报 DC 税的条件（居民 / 183 天 / part-year / 军人）；D-40 表格；4 月 15 日截止；OTR 征管。 |
| Sales and Use Tax | https://otr.cfo.dc.gov/page/sales-and-use-tax | DC 官方 | 2026-12-15 | 官方页说明 DC 销售与使用税与 FR-329 申报入口。 |
| Business Taxes | https://otr.cfo.dc.gov/page/business-tax | DC 官方 | 2026-12-15 | 官方页说明 DC 公司所得税与 unincorporated business tax。 |
| Employer Withholding | https://otr.cfo.dc.gov/page/employer-withholding | DC 官方 | 2026-12-15 | 官方页说明雇主预扣登记与申报。 |

## 失败 / 未取得正文 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| https://dlcp.dc.gov | 域名可达但本轮未取得正文（实体注册页） | 只作线索；断言降 C/D，须现场复核 |

## 机器证据（record_evidence.py 写入，禁止手工修改）
| 证据ID | 断言 | URL | HTTP | 抓取时间(UTC) | 正文哈希 | 原文摘录 |
|---|---|---|---|---|---|---|
| EV-DC-A3-20261217-5a98a08f | A3 | https://otr.cfo.dc.gov/page/business-tax | 200 | 2026-12-17T03:12:10+00:00 | `7e608be280c925b4…` | Unincorporated Business Franchise taxpayers. |
| EV-DC-A1-20261217-2b06efeb | A1 | https://otr.cfo.dc.gov/book/individual-income-tax-filing | 200 | 2026-12-17T03:11:58+00:00 | `f0a163f5bb65f96f…` | Individual Income Tax Filing / otr Skip to main content otr Office of Tax and Revenue OTR to Hold Annual Tax Practitioner’s Institute Workshop on January 12, 20 |
