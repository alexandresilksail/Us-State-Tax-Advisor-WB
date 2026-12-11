---
last_verified: 2026-12-11
review_by: 2099-12-31
watch: "历史存档，仅追溯时参考，不再主动维护"
---

# 加州试点报告（California Pilot — 架构决策实测）

> 目的：不生成完整 ca/ 州包，而是"真做一遍"来实测三件事——①检索成本与失败率；②17 文件模板的裁剪需求；③单一 topic-catalog 加一州的规模。用数据反推"catalog 是否分区、模板是否裁剪"。
> 试点日期：2026-12-11。所有页面为本次实际打开；失败页一并记录，严禁作为来源。
> 本文件是**架构评估证据**，不是加州税务规则来源；不含税率 / 门槛 / 日期。

## 一、实测的官方页面清单（本次实际打开）

| # | URL | 机关 | 结果 | 该页列出的服务项 / 观察 |
|---|---|---|---|---|
| 1 | sos.ca.gov/business-programs/business-entities | CA SOS | ✅ 200 | Business Entities：140+ 在线 filing、name reservation、certificates of status、statements of information（年报/双年报）、assumed name、service of process、information requests、Corporations Code；无 LLCTA 类州级披露入口 |
| 2 | ftb.ca.gov/businesses/index.html | FTB | ❌ 404 | 猜测路径失效 |
| 3 | ftb.ca.gov/businesses/index.shtml | FTB | ✅ 200（更新 2025-09-27） | Business filing：doing business、corporations、LLC、partnership、sole prop、apportionment、business tax rates、credits（California Competes、research、PTE elective tax 等） |
| 4 | cdtfa.ca.gov | CDTFA | ⚠️ 部分 | 仅渲染出导航壳："Tax & Fee Rates"、digital products 2027 起说明；税种清单未静态呈现 |
| 5 | edd.ca.gov/en/payroll_taxes/ | EDD | ❌ CloudFront 403 | 请求被拦，两次不同路径均 403 |
| 6 | dir.ca.gov | DIR | ✅ 200 | Employers：license/permit、workers' comp、public works、wage、Cal/OSHA、apprenticeship |
| 7 | edd.ca.gov/en/payroll_taxes/employer_payroll_taxes/ | EDD | ❌ 404 | 路径失效 |
| 8 | abc.ca.gov | ABC | ✅ 200 | Licensing（apply/fees/forms/online/lookup）、Enforcement、Education；明确酒牌与 cannabis/hemp 分列 |
| 9 | dcc.ca.gov | DCC | ❌ WebFetch 本地回退被禁用 | 工具层限制，非页面 404；需换方式打开 |
| 10 | oag.ca.gov/charities | CA AG | ✅ 200 | Registry of Charities and Fundraisers：initial reg、renewal、delinquency、dissolution、raffles、professional fundraisers、fundraising platforms；表格 CT-1/RRF-1/CT-TR-1；2026-08-25 启用新 Online Filing Service |
| 11 | cdtfa.ca.gov/taxes-and-fees/sales-use-tax.htm | CDTFA | ❌ 404 | 猜测路径失效（实际站点结构不同） |

**成本实测小结**：11 次尝试 → 成功 6、失败 5（2×404、2×403、1×工具限制），**失败率 ≈ 45%**。即便只用官方入口，加州官网的 CloudFront 拦截与路径迁移也让"每州实开 ≥3 深链/文件 × 17 文件 ≈ 51 页"的设想成本很高——按此失败率需约 90+ 次尝试才能凑齐，且 EDD/CDTFA 这类关键机关页面根本打不开。

## 二、模板裁剪实测（17 文件结构在加州是否成立）

按 `state-pack-template.md` 的 17 文件逐项评估：

| 文件 | 加州适配性 | 结论 |
|---|---|---|
| overview / sources / entity-registration / tax-administration / credits-incentives / licenses-permits / other-compliance / verification-notes | ✅ 有对应机关与内容 | 保留 |
| income-tax / business-tax / employer-payroll / estate-tax / real-estate-transfer / special-taxes | ✅ FTB/CDTFA/EDD 均有对应税种，但 EDD 页面受阻 | 保留（来源获取难） |
| sales-use-tax | ✅ CDTFA 主管，但官网静态渲染差 | 保留（来源获取难） |
| **local-\<city\>.md** | ⚠️ 加州主要城市（LA / SF / San Diego）**无 NYC 式地方个人所得税 / 企业税层**；主要是销售税附加区、房产税、商业执照 | **必须裁剪**：改为 `local-overview.md`，内容为"加州无显著地方所得税层 + 地方销售税区 / 房产税 / 许可"，而非罗列城市税种 |
| property-tax | ✅ 加州房产税由县 assessor 征收，有 Prop 13 等特色 | 保留（内容重写） |
| **entity-registration 中的 LLCTA 段** | ❌ LLCTA 是纽约州法，加州无对应 | **必须删除**：LLCTA / FinCEN BOI 双轨是 NY 特例，加州包只保留联邦 BOI 单一主题 |

**裁剪结论**：17 文件模板不能原样套用。至少 2 处必改——`local-<city>.md` → `local-overview.md`（地方层语义不同）；entity-registration 删除 NY 专属 LLCTA 段。若强行套用，会产生"加州 NYC 地方税""加州 LLCTA 披露"这类幻觉内容，直接违反跨州隔离铁律。

## 三、目录规模实测

- NY catalog 现状：**200 主题条目**（专题级 47 / 导航级 153）。
- 加州机关清单（SOS + FTB + CDTFA + EDD + DIR + ABC + DCC + AG）覆盖的主题与纽约高度重叠（税务 / 实体 / 许可 / 慈善 / 雇主四大类），但地方税层显著更薄（无 NYC 式城市税）。
- 估算：加加州约新增 **150–180 行**（略少于 NY，因地方层薄）。单表累计约 350–380 行。
- 外推 51 辖区：约 **200 × 51 ≈ 10,000 行**。单次 grep / 人工审阅 1 万行表格不可维护。
- 结论：**catalog 必须分区**——建议改为 `topic-catalog.md`（全局索引 + 指向各州分区文件）+ `references/catalogs/<state>.md`（每州分区）。这与 grill Q1 的试点目的吻合。

## 四、反推的架构决策建议（供用户裁决，本试点不擅自执行）

1. **catalog 分区**：由全局单表改为"全局索引 + 每州分区文件"，避免 1 万行不可维护。
2. **模板裁剪**：`state-pack-template.md` 增加"地方层文件按州情裁剪"规则——有显著地方所得税层（NY/NYC）用 `local-<city>.md`，无则用 `local-overview.md`；NY 专属法（LLCTA）不迁移。
3. **深链成本上调**：每文件 ≥3 深链 → 每文件 ≥2 深链即可（机检脚本已是 ≥2），因加州官网失败率 ~45%，凑 3 个不现实；把省下的预算放在"每机关至少 1 个可用入口 + 失败页明示"。
4. **未建完整 ca/ 包**：本试点只产出本评估报告；是否正式建加州州包，待用户看完本报告决定。

## 五、不确定 / 需确认

- EDD（UI / SDI / PFL / withholding）与 CDTFA（销售税）的关键页面本次未成功打开，这两个是加州雇主与销售税的核心来源。若正式建州包，需换浏览器自动化或搜索引擎缓存获取，否则这些主题只能标"导航级 / 待核实"。
- DCC（大麻）页面因工具限制未打开，大麻许可主题在加州暂无法建专题级证据。
