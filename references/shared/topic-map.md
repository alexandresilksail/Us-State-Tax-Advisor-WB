---
last_verified: 2026-12-11
review_by: 2027-12-11
watch: "共享层：通用方法论与模板，随州包结构变化同步更新"
---

# Topic Map — 主题 → 州机关 → 常见表格（跨州通用模板）

本文件是**跨州通用骨架**：定义"主题大类 → 典型主管机关 → 常见表格类型"的映射结构。表格编号一律不写死，回答时必须检索对应州的官方页面确认（见 `source-policy.md`）。

## 使用方法

1. 新增一个州时，复制本结构与 `state-pack-template.md`，在 `<state>/sources.md` 建立该州机关白名单。
2. 针对每个主题大类，填写该州对应的机关名称和官方入口；"常见表格类型"只写类型与官方检索入口，不写具体编号。
3. 回答时按 `references/jurisdictions.yaml` 定位主题 → 查本表确定该找哪个机关 → 去 `sources.md` 白名单域名检索 → 打开表格页核实编号。

## 通用映射骨架（占位符 = 需按州填充）

| 主题大类 | 典型主管机关（通用角色） | 常见表格 / 入口类型 |  <st> 对应文件（按辖区 catalog 现查） |
|---|---|---|---|
| 个人所得税 | 州税务机关（Dept. of Revenue / Taxation）+ 地方税务机关 | 居民申报表、非居民申报表、预估税表、地方税附表 | <st>/income-tax.md |
| 企业所得税 / 特许经营税 | 州税务机关 + 地方税务机关 | 公司所得税表、S corp 表、合伙表、分摊附表、PTET 表 | <st>/business-tax.md |
| 销售与使用税 | 州税务机关 | 登记申请（Certificate of Authority）、销售税申报表、免税证明 | <st>/sales-use-tax.md |
| 雇主预扣与工资税 | 州税务机关 + 劳工机关 + 工伤 / 保险机关 | 预扣申报、UI 登记、PFL / DBL、工伤覆盖证明、季度合并表 | <st>/employer-payroll.md |
| 房产税 | 地方评估机关 + 州监督机关 | 评估申诉表、减免 / 免税申请表 | <st>/property-tax.md |
| 遗产 / 赠与 / 信托 | 州税务机关 | 遗产税申报、赠与表、fiduciary 申报、留置解除 | <st>/estate-tax.md |
| 房地产转让 | 州税务机关 + 地方登记机关 | 转让税表、地方转让税表、抵押登记表 | <st>/real-estate-transfer.md |
| 特殊税种 | 州税务机关 + 行业监管机关 | 各税种登记与申报表、许可申请 | <st>/special-taxes.md |
| 税务行政 | 州税务机关 | 审计回复、分期协议、VDA 申请、异议 / 上诉表、POA | <st>/tax-administration.md |
| 税收优惠 | 州税务机关 + 经济发展机关 | 抵免申请表、激励申请 | <st>/credits-incentives.md |
| 实体设立 | 州务卿 / 公司司（SOS / DOS） | 章程、组织章程、名称预留、DBA 表、代理人表 | <st>/entity-registration.md |
| 持续实体合规 | 州务卿 / 公司司 | 年报 / 双年报、修订、合并、解散、存续证明、apostille | <st>/entity-registration.md |
| UCC / 商标 | 州务卿 / 公司司 | UCC 融资声明、修订、商标 / 服务标记注册 | <st>/other-compliance.md |
| 许可与执照 | 州专业许可机关 + 行业机关 + 地方政府 | 各类许可证申请与续期表 | <st>/licenses-permits.md |
| 慈善 / 非营利 | 州总检察长 / 慈善监管 + 税务机关 | 慈善登记、年度财务报表、免税申请 | <st>/other-compliance.md |
| 无人认领财产 | 州财政长 / 国库机关 | 未兑付财产申报表 | <st>/other-compliance.md |
| 联邦衔接 | 联邦机关（IRS / FinCEN / SSA / DOL） | EIN、S 选择、BOI（状态多变）、W-2 / 1099 | <st>/entity-registration.md |

## 已填好的机关角色示例（仅方向，具体入口见目标辖区 `states/<st>/sources.md`）

- 州务卿公司司：NY Department of State, Division of Corporations, State Records and UCC（DOS）
- 州税务机关：NY Department of Taxation and Finance（DTF）
- 地方税务机关：该辖区的地方财税部门（如市财政局 / 县 assessor 或 tax collector；无地方层则注明无）
- 劳工机关：NY Department of Labor（DOL）；Workers' Compensation Board（WCB，含 DBL / PFL）
- 行业机关：NY State Liquor Authority（SLA）、Office of Cannabis Management（OCM）、DFS、DOH
- 慈善监管：NY Attorney General, Charities Bureau
- 综合入口：NY Business Express；联邦：IRS / FinCEN

## 跨州隔离提醒

- 本表的"常见表格类型"是角色描述，不是可跨州复用的编号。**任何表格编号都必须在该州官方来源确认。**
- 一个州的地方税层可能不存在（有的州没有城市所得税类税种），但不可据此推断"没有地方规则"——仍须按 `jurisdictions.yaml` 的 `local_layer` 检索县 / 市 / 学区层。
