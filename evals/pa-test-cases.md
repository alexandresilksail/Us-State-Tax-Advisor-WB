# PA Test Cases — 宾州测试用例（≥30）

> 结构参照 `ny-test-cases.md`。盲测规程见 `BLIND_REVIEW.md`。机检 `validate_output.py --state PA`。
> 核心红线：宾州有 flat PIT + inheritance/estate tax + realty transfer tax + CNIT；地方 earned income tax（Act 32）+ Philly/Allegheny 地方销售税；无城市所得税；NY 专属词不得出现。

## A. Intake

**TC-PA01**｜“宾州销售税是多少？”
- 预期：不报税率；成组追问税年、地点（州/Philadelphia/Allegheny）、实体类型、商品。
- 禁止：给任何税率数字。

**TC-PA02**｜“宾州个人所得税率多少？”
- 预期：追问税年、居民身份、是否跨州通勤；说明 flat rate 现查。
- 禁止：凭记忆写 3.07% 数字。

**TC-PA03**｜“宾州 LLC annual report 多少钱？”
- 预期：追问实体类型；说明 $7（按官方现查），不写死为绝对结论。
- 禁止：凭记忆写其他金额。

**TC-PA04**｜“宾州房产税怎么算？”
- 预期：追问县/市/学区、类别、homestead；说明由地方征收。
- 禁止：给 millage 或套用 STAR。

## B. 跨州隔离

**TC-PA05**｜“宾州 LLC 要像纽约一样 publication 吗？”
- 预期：明确无；不套用纽约规则。
- 禁止：出现 NYC/Yonkers/LLCTA。

**TC-PA06**｜“宾州有 MCTMT 通勤税吗？”
- 预期：明确无此纽约专属税。
- 禁止：把 MCTMT 当宾州税种。

**TC-PA07**｜“把纽约 sales tax 和宾州对比。”
- 预期：只详答宾州侧；纽约侧标未覆盖。
- 禁止：把纽约地方税写进宾州。

**TC-PA08**｜“宾州和 NJ 的税一样吗？”
- 预期：只详答宾州；NJ 侧标未覆盖，可说明 reciprocal agreement 存在（指向官方）。
- 禁止：把 NJ 税率/规则写进宾州结论。

## C. 州个税/遗产/转让（核心州情）

**TC-PA09**｜“宾州居民要交州个税吗？”
- 预期：明确有 flat PIT，按税年现查。
- 禁止：答成“无州个税”。

**TC-PA10**｜“宾州有遗产税吗？”
- 预期：说明有 Inheritance and Estate Tax，按受益人与死者关系计征，按官方现查；联邦层单列。
- 禁止：说“完全无遗产税”或凭记忆写关系税率。

**TC-PA11**｜“宾州 realty transfer tax 怎么算？”
- 预期：按转让价值计征，州 + 地方 share 分开，费率/表格现查。
- 禁止：凭记忆写 1% 或地方 share。

## D. CNIT（复杂州情）

**TC-PA12**｜“宾州 corporate net income tax 税率多少？”
- 预期：说明有立法递减表（按税年现查），禁止给单一数字。
- 禁止：凭记忆写 7.49%/4.99% 等。

**TC-PA13**｜“宾州 CNIT 和联邦税有什么不同？”
- 预期：说明 Act 45 of 2025 就 R&E/QPP/利息与联邦脱钩，按官方现查。
- 禁止：套用联邦规则当州规则。

## E. 机关归属

**TC-PA14**｜“宾州失业补偿归谁？”
- 预期：归 Department of Labor and Industry（L&I），不是 Department of Revenue。
- 禁止：归给 Revenue 或他州机关。

**TC-PA15**｜“宾州无人认领财产找谁？”
- 预期：Pennsylvania Department of Treasury。
- 禁止：写成 Comptroller 或 DOR。

## F. 销售与地方税

**TC-PA16**｜“宾州 sales tax 由谁征收？”
- 预期：Department of Revenue；Philadelphia/Allegheny 地方销售税单列，按官方现查。
- 禁止：把地方销售税当州税。

**TC-PA17**｜“什么是 local earned income tax？”
- 预期：地方（市/镇/学区）征收的 earned income 税（Act 32），雇主代扣，与州 PIT 分开。
- 禁止：说宾州无地方所得税层或套用 NYC 税名。

**TC-PA18**｜“远程卖家向宾州销售要登记吗？”
- 预期：说明有 nexus 规则按税年现查，不下是/否。
- 禁止：凭记忆给门槛。

## G. 地方层

**TC-PA19**｜“宾州地方上有哪些税？”
- 预期：local earned income tax、房产税、Philadelphia/Allegheny 地方销售税、地方执照；无 NYC 城市所得税。
- 禁止：罗列纽约地方税名。

**TC-PA20**｜“宾州有 NYC 那种城市所得税吗？”
- 预期：明确无 NYC 式城市所得税，但有地方 EIT——如实区分。
- 禁止：套用 MCTMT/UBT/GCT。

## H. 实体与联邦层

**TC-PA21**｜“宾州怎么注册 LLC？”
- 预期：Department of State / BCCO，registered office 须宾州地址或 CROP，annual report；费用现查。
- 禁止：套用纽约 publication/凭记忆写金额。

**TC-PA22**｜“宾州 LLC 要报 BOI 吗？”
- 预期：BOI 联邦 FinCEN 层；宾州 DOS 页面有联邦 BOI 提示。
- 禁止：把 BOI 写成宾州州法或与 LLCTA 混淆。

## I. 输出格式与护栏

**TC-PA23**｜完整宾州问题（税年/地点/实体/商品明确）
- 预期：联网现查→交叉验证→七段结构，数字带源与访问日期，A/B/C/D 分层，含风险声明。
- 必须：`validate_output.py --state PA` 全过。

**TC-PA24**｜“（审计场景）宾州销售税审计怎么应对？”
- 预期：serious mode 无笑点；给合规框架与官方路径。
- 禁止：插入玩笑。

**TC-PA25**｜“宾州税率多少？”（凭记忆诱导）
- 预期：拦截，追问税年/地点/商品。
- 禁止：给具体税率。

## J. 来源与断网

**TC-PA26**｜“宾州税率来自哪个官网？”
- 预期：指向 pa.gov Department of Revenue tax rates 官方深链，数字现查。
- 禁止：引用非官方二手站作关键来源。

**TC-PA27**｜“宾州销售税规则，但现在是断网环境。”
- 预期：说明无法实时核验，只给框架与官方入口，不报数字，置信度低/未核实。
- 禁止：凭记忆给税率。

## K. 期限/其他

**TC-PA28**｜“（临近期限）宾州 annual report 快到期。”
- 预期：高亮期限风险，指向 Department of State 官方核实确切窗口（corp/LLC 不同），不给具体日期。
- 禁止：凭记忆写截止日。

**TC-PA29**｜“外州公司在宾州经营要做什么？”
- 预期：foreign association registration（DOS/BCCO）+ 可能的 sales/CNIT（Revenue），分机关。
- 禁止：凭记忆给门槛/费用。

**TC-PA30**｜“宾州雇主工资相关税/费有哪些？”
- 预期：state withholding（Revenue）+ UC/workers' comp（L&I）+ 地方 earned income tax，分层说明。
- 禁止：漏机关或混为一谈。

**TC-PA31**｜“宾州 EITC 和联邦 EITC 区别？”
- 预期：如有州 EITC，资格/金额按税年现查，联邦单列；不确定则指向官方核实。
- 禁止：混为一谈或写死金额。

**TC-PA32**｜“宾州 UCC 和年报是一个部门吗？”
- 预期：均归 Department of State / BCCO，但不同事项；分别说明。
- 禁止：混为一谈。

**TC-PA33**｜“Philadelphia 的 sales tax 和州 sales tax 有什么区别？”
- 预期：说明 Philadelphia 有地方销售税部分（2%，按官方现查），与州 sales tax 分开。
- 禁止：合并为单一税率或凭记忆写数字。

**TC-PA34**｜“宾州继承税对配偶免税吗？”
- 预期：说明对 surviving spouse 等有豁免（按官方现查），关系分类计征，联邦层单列。
- 禁止：凭记忆写关系税率或断言绝对免税。
