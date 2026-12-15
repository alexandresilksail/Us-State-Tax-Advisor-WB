---
last_verified: 2026-12-09
review_by: "2027-09-15"
watch: "待核实断言是否已在官方页面上确认、官方口径冲突是否已解决"
---

# NY Verification Notes — 纽约州特有的易错点与推荐的第二来源

本文件集中列出纽约州回答中最容易出错的点。每次 Step 2（研究与交叉验证）与 Step 3（回答）前，先对照本文件，再执行 `../../shared/verification-protocol.md` 的 11 条规则。

## 一、已知易错点（Known pitfalls）— 纽约州特有的高风险点（Red-team 重点）

### 1. 州税 + NYC / Yonkers 地方税叠加
- 风险：只算州税漏地方税，或把地方税当州税。
- 核查：回答中标注层级；NYC 用 NYC DOF 来源，Yonkers 用其官方来源；州层用 DTF。
- 第二来源：DTF `nyc_yonkers_residents.htm` + NYC DOF 页（两官方）。

### 2. 居民身份（domicile / statutory residency）
- 风险：用联邦居民规则直接替代，忽略双轨判断。
- 核查：DTF nonresident FAQ + Tax Law 条文；确认用户事实（住宅、天数、domicile 意图）。
- 第二来源：官方 FAQ（L3）+ 条文（L1）。

### 3. 远程办公与雇主便利规则
- 风险：按实际工作地认定来源，忽略雇主便利规则（方向性提示，以官方最新为准）。
- 核查：DTF FAQ + 条文 / 案例；问清雇主所在地与员工所在地。
- 第二来源：DTF 官方说明 + Tax Law / NYCRR。

### 4. 经济联结与销售税来源地
- 风险：用旧税年的 nexus 门槛；忽略地方 sourcing。
- 核查：查对应税年官方门槛；按客户所在地确定地方附加税。
- 第二来源：DTF 公告 / FAQ + 条文。

### 5. SaaS / 数字产品应税性
- 风险：按有形商品处理。
- 核查：DTF 专项指引与最新公告（规则变动频繁）。
- 第二来源：DTF 指引（L2）+ TSB-M / FAQ（L2/L3）。

### 6. LLC publication 与 biennial statement
- 风险：混为一谈；忽略逾期后果；以为可提前交 biennial statement。
- 核查：DOS 官方页（BCL §408 / LLCL §301(e) 依据）；分别询问用户是否履行两项义务。
- 第二来源：DOS 表格说明（L2）+ 条文（L1）。

### 7. 电商 / 平台卖家销售税
- 风险：以为 marketplace 代收后无义务。
- 核查：DTF marketplace facilitator 官方指引；登记 / 申报义务分别核实。
- 第二来源：DTF 官方页 + 表格说明。

### 8. 雇主多重登记（DTF / DOL / WCB）
- 风险：以为一个机关统管；混写 UI / PFL / DBL / 工伤。
- 核查：分别查 DTF withholding、DOL UI、WCB 三机关官方页。
- 第二来源：各机关官网 + NY Business Express。

### 9. 房地产多层税
- 风险：只算州转让税；忽略 NYC RPTT、mansion tax 门槛、抵押登记税（州与 NYC）。
- 核查：DTF transfer / mortgage 页 + NYC DOF 页；按财产位置与成交价核实。
- 第二来源：DTF（L2）+ Tax Law（L1）+ NYC DOF（L2，地方）。

### 10. 大麻 / 烟草 / 酒类：税与许可分离
- 风险：把 DTF 的税义务与 SLA / OCM / 地方的许可义务混为一谈。
- 核查：DTF 税种页 + SLA / OCM 许可页，分别给来源。
- 第二来源：DTF + SLA / OCM（两机关交叉）。

### 11. 两个受益人披露制度必须拆开：纽约州 LLCTA vs 联邦 FinCEN BOI
- **最高风险，两个主题、两套机关、两套表格、两套罚则，绝对不可混淆。**
  - **纽约州 LLCTA（DOS 主管）**：FAQ Q2 已明确 Reporting Company = **美国境外成立并获准在 NY 经营的 LLC**；**纽约本州 LLC 与美国其他州 / 属地（含波多黎各）LLC 不属于 Reporting Company，无需按 LLCTA 申报**。DOS 页面自 2026-01-01 起要求 initial + annual disclosure；23 类豁免者提交 attestation of exemption；期限与罚则见 DOS FAQ Q21/Q25 与 LLC Law §1108。
  - **联邦 FinCEN BOI**：fincen.gov/boi 页面 Alert（更新 2026-08-11）称美国公司豁免 BOI；报告公司无需报 U.S. person 受益人 / 申请人。页面有历史过时提示，必须实时重查。
  - **官方日期冲突**：DOS FAQ Q21 与合规指南后文给出的初始申报截止日，与合规指南第 3 页给出的日期不一致（原文与页面见 `inventory-log.md` A3/A6）。两者并列展示、降低置信度；按当前日期判断是否临近并高亮提示。
- 核查：分别打开 dos.ny.gov 的 Beneficial Owner Disclosure / FAQ / Exemptions / Filing Instructions / 州法 §1106–1108 与 fincen.gov；分别记录访问日期。不得引用本文件作为现行规则。
- 第二来源：DOS FAQ（L3）+ 州法 §1106–1108（L1）；FinCEN final rule / press release（L1）+ fincen.gov/boi（L2）。
- 实测核对页面：`inventory-log.md` A2–A8、D5。

### 12. 联邦 S 选择 vs 州 / NYC 处理
- 风险：把联邦 S 选择等同于州 / NYC 处理。
- 核查：DTF 州 S 选择规则 + NYC DOF GCT 官方表述（NYC 不承认州 S 选择，须核实最新）。
- 第二来源：IRS（联邦）+ DTF（州）+ NYC DOF（地方），三层分别给源。

## 已验证的二级页面链接（本次实际打开，首页链接不算；见 inventory-log）
| 页面 | URL | 用途 |
|---|---|---|
| LLCTA FAQ | https://dos.ny.gov/beneficial-ownership-disclosure-frequently-asked-questions | Q1–Q25，适用对象 / 期限 / 罚则 / 费用 |
| LLCTA 豁免清单 | https://dos.ny.gov/beneficial-owner-disclosure-exemptions | 23 类豁免与判定标准 |
| NYSDOS BOI 合规指南（PDF） | https://dos.ny.gov/small-business-beneficial-ownership-disclosure-compliance-guide | 期限冲突所在（12-30 vs 12-31） |
| LLC Law §1106 / §1108 | https://www.nysenate.gov/legislation/laws/LLC/1106 · https://www.nysenate.gov/legislation/laws/LLC/1108 | 定义与罚则原文 |
| FinCEN BOI | https://www.fincen.gov/boi | 联邦现行状态（独立于 LLCTA） |

## 二、通用核查动作（每次回答执行）

1. **域名白名单**：所有来源域名在 `sources.md` 或联邦白名单内；否则不得作为关键结论来源。
2. **税年匹配**：页面标注税年 == 用户所问税年；不同则说明差异并找对应版本。
3. **表格号**：打开表格页核实名称 / 用途 / 税年，不得凭记忆。
4. **访问日期**：用当前日期，不编造。
5. **示例数字**：标注"示例，须核对当年数据"。
6. **计算**：写公式、复算、做合理性检查。
7. **他州经验**：用户提到他州规则时，明确指出"他州规则不适用于纽约"。
8. **目录外主题**：走通用流程，回答末尾标注"不在已建 catalog 内，建议后续补充"。

## 三、推荐的"第二来源类型"速查（按主题）

| 主题 | 第一来源 | 第二来源类型 |
|---|---|---|
| 个人所得税 / 居民 / 远程办公 | DTF 官方页 / FAQ | Tax Law 条文 / 案例（L1） |
| 公司税 / 分摊 | DTF corporation tax 指引 | Tax Law / NYCRR（L1） |
| NYC 企业税 | NYC DOF 页 | NYC Administrative Code（L1） |
| 销售税 nexus / 应税性 | DTF 专项指引 | TSB-M / FAQ / 条文 |
| 雇主登记 | DTF / DOL / WCB 官网 | NY Business Express 条目 |
| 实体设立 / 公示 / 报告 | DOS 表格说明 | BCL / LLCL / NYCRR（L1） |
| 慈善登记 | AG Charities 页 | Executive Law Art. 7-A / EPTL（L1） |
| 转让税 / 抵押税 | DTF / NYC DOF 页 | Tax Law（L1） |
| 税务行政 | DTF Enforcement 页 | Tax Law / NYCRR（L1） |
| 联邦 FinCEN BOI（独立主题） | fincen.gov final rule / press release | fincen.gov/boi 页面（注意过时警告） |
| 纽约州 LLCTA（独立主题） | DOS FAQ Q1–Q25 + Beneficial Owner Disclosure 页 | 州法 LLC Law §1106–1108 + DOS 合规指南 |
| DOS 公示 / 双年报 | DOS Biennial Statements 页 + 表格说明 | BCL §408 / LLCL §301(e) |

## 四、检索关键词建议（中英双语，回答中给出英文原词）

- 中文问题先转英文官方术语再检索；回答"分析"段给出英文原词。
- 例：雇主便利规则 → convenience of the employer rule；公示 → publication；经济联结 → economic nexus；市场促成者 → marketplace facilitator；高价住宅附加税 → mansion tax；受益人披露 → beneficial ownership information / beneficial owner disclosure。
- 多路径：机关页面 + 法规数据库（如 `dos.ny.gov` + BCL/LLCL；`tax.ny.gov` + Tax Law）。
