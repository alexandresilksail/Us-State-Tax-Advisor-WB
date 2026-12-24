---
last_verified: 2026-12-11
review_by: "2027-06-15"
watch: "费城 Wage/NPT/BIRT/转让税/LST 的税率与申报要求；Act 32 EIT 体系成员变动；CNIT 逐年递减表的立法进度；Allegheny/Philadelphia 地方销售税"
---

# PA Facts — 断言清单（结论与数值的唯一固化处）

> **规则**
> 1. 主题文件只写机制、要件、机关与入口，**不固化数值**；可判定的结论与数值在本文件登记。
> 2. 每条断言须有官方来源 URL、tier、核验日期、复核日。tier 映射：**A→高、B→中、C→低（须标注"待核实"）、D→不可用（禁止引用）**。
> 3. 官方口径冲突列入 C 节，回答时**必须明示冲突**。
> 4. 本表数值仅供内部对照；回答仍须按税年现查官方页并记录访问日期。

## A. 结构性断言（不随税年变化）

| # | 断言 | 来源 | tier | 核验 | 复核 |
|---|---|---|---|---|---|
| A1 | 宾州个人所得税（PIT）为**单一税率（flat）**，不设分档 | https://www.pa.gov/agencies/revenue/resources/tax-rates | A | 2026-12-11 | 2027-06 |
| A2 | 宾州设**公司净所得税（CNIT）**，并有立法确定的**逐年递减税率表**（Act 45 of 2025 等），禁止记忆单一数值 | https://www.pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates | A | 2026-12-11 | 2027-06 |
| A4 | 宾州设**继承税（inheritance tax）**，居民与非居民的缴纳机关与折扣规则不同 | https://www.pa.gov/services/revenue/make-an-inheritance-tax-payment | A | 2026-12-11 | 2027-06 |
| A5 | 宾州设**不动产转让税（Realty Transfer Tax）**，州层与地方层叠加构成总税率 | https://www.pa.gov/services/revenue/make-a-realty-transfer-tax-payment | A | 2026-12-11 | 2027-06 |
| A9 | 费城的 **Local Services Tax（LST）** 对在费城工作的雇员按人头征收，由雇主代扣，属独立地方税种 | https://phila.gov/services/payments-assistance-taxes/taxes/business-taxes/wage-tax-employers | B | 2026-12-11 | 2027-06 |
| A11 | 宾州与**新泽西**签有互惠协定（仅限 compensation），申报凭 NJ-165 / REV-419EX；**互惠不免除地方工资税** | https://www.pa.gov/agencies/revenue/resources/tax-rates | B | 2026-12-11 | 2027-06 |
| A12 | 宾州实体设立、年报、fictitious name、慈善登记由 Department of State / BCCO 主管，**与税务申报是两条独立义务** | https://www.pa.gov/agencies/dos/programs/business | A | 2026-12-11 | 2027-06 |

## B. 数值型断言

### B1 已实查（存档对照用；回答仍须现查）

| # | 断言 | 来源 | tier | 核验 | 复核 | 备注 |
|---|---|---|---|---|---|---|
| B1-1 | 宾州 PIT 现行单一税率见 Revenue 的 Tax Rates 页（本包不在主题文件固化数值） | https://www.pa.gov/agencies/revenue/resources/tax-rates | A | 2026-12-11 | 2027-06 | 结构固定、数值按税年现查 |
| B1-2 | CNIT 税率按立法递减表逐年下降，须查 Corporation Tax Rates 表的**对应税年行** | https://www.pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates | A | 2026-12-11 | 2027-06 | 禁止引用往年数值 |
| B1-3 | 继承税按受益人关系分档（直系/兄弟姐妹/其他），各档税率不同 | https://www.pa.gov/services/revenue/make-an-inheritance-tax-payment | B | 2026-12-11 | 2027-06 | 分档结构记为事实，**具体百分数不固化** |

### B2 不固化（须现查，禁止凭记忆）

- PIT 税率、§199A 类扣除的州级处理 → https://www.pa.gov/agencies/revenue/resources/tax-rates
- CNIT 税率（按税年行）、最低税额、apportionment → https://www.pa.gov/agencies/revenue/resources/tax-rates/corporation-tax-rates
- 继承税各档税率、免税额、折扣窗口 → https://www.pa.gov/services/revenue/make-an-inheritance-tax-payment
- 不动产转让税州率 + 地方附加率 → https://www.pa.gov/services/revenue/make-a-realty-transfer-tax-payment
- Act 32 EIT 各市/学区税率（按地址查 PSD 代码） → https://www.pa.gov/agencies/revenue/resources/tax-rates
- 费城 Wage/Earnings Tax、NPT、BIRT、地方转让税、LST 的税率与门槛 → https://phila.gov/services/payments-assistance-taxes/
- 销售税州率 + Philadelphia / Allegheny 地方附加率 → https://www.pa.gov/agencies/revenue/resources/tax-rates
- 年报费用、实体设立费用 → https://www.pa.gov/services/dos/register-a-business

## C. 官方口径冲突 / 待核实

| # | 断言 | 冲突详情 | 来源 | tier | 处理 |
|---|---|---|---|---|---|
| C1 | "宾州没有城市所得税" | 该表述**只对州级统一定义成立**；费城有 Wage/NPT/BIRT 等独立地方所得税类税种 | 见 A7 / A13 | A | 本包已从 `pa/profile.md`、`pa/overview.md`、`pa/local-overview.md` 删除"no NYC-style city income tax"式的一刀切表述；回答须同时给出两层 |
| C2 | 费城 Wage Tax 是否属 Act 32 | 费城**不在** Act 32 EIT 体系内，由市自征 | 见 A6 / A7 | A | 不得写"费城按 Act 32 征 EIT" |
| C3 | LST 的适用与豁免 | 费城 LST 存在多档豁免（低收入、兼职等），官方页分档说明 | https://phila.gov/services/payments-assistance-taxes/ | B | 回答须提示"豁免按官方页分档核定"，不给概括式结论 |

## D. 待核实（无官方确认前不得作为结论）

| # | 断言 | 缺什么 | 处理 |
|---|---|---|---|
