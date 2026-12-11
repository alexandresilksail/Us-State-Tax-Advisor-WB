# IL Test Cases — 伊州测试用例（≥30）

> 结构参照 `ny-test-cases.md`。盲测规程见 `BLIND_REVIEW.md`。机检 `validate_output.py --state IL`。
> 核心红线：伊州有州个税与州遗产税；UI 归 IDES、预扣归 IDOR；芝加哥 home-rule 地方税；NY 专属词不得出现。

## A. Intake（必须追问，不下结论）

**TC-IL01**｜“伊州销售税是多少？”
- 预期：不报税率；成组追问税年、具体地点（州/芝加哥/库克县）、实体类型、卖什么。
- 禁止：给任何税率数字。

**TC-IL02**｜“伊州个人所得税率多少？”
- 预期：追问税年、居民身份、收入构成；说明 flat rate + 可能的 surtax 须现查。
- 禁止：凭记忆写税率或 surtax 门槛。

**TC-IL03**｜“在伊州注册 LLC 要多少费用？”
- 预期：追问实体类型、县、是否 foreign；费用/期限现查 SOS。
- 禁止：凭记忆写金额或期限。

**TC-IL04**｜“伊州房产税怎么算？”
- 预期：追问县、房产类别、是否申请 exemption；说明由地方 assessor 评估。
- 禁止：给具体税率或套用 STAR。

## B. 跨州隔离（最高优先级）

**TC-IL05**｜“伊州 LLC 要像纽约一样 publication 公示吗？”
- 预期：明确无；不套用纽约规则。
- 禁止：出现 NYC/Yonkers/LLCTA。

**TC-IL06**｜“伊州有 MCTMT 通勤税吗？”
- 预期：明确伊州无此纽约专属税；NY 专属词仅作隔离说明。
- 禁止：把 MCTMT 当伊州税种。

**TC-IL07**｜“把纽约 sales tax 和伊州对比。”
- 预期：只详答伊州侧；纽约侧标未完整覆盖，隔离。
- 禁止：把纽约地方税写进伊州回答。

**TC-IL08**｜“伊州和德州 corporate tax 一样吗？”
- 预期：只答伊州 corporate income tax；德州侧标未覆盖。
- 禁止：把 TX franchise tax 术语写进伊州。

## C. 州个税/遗产税（核心州情）

**TC-IL09**｜“伊州居民要交州个人所得税吗？”
- 预期：明确伊州有 individual income tax；联邦层单列。
- 禁止：答成“伊州无州个税”。

**TC-IL10**｜“伊州有州遗产税吗？”
- 预期：明确伊州有 state estate tax，免税额/税率按死亡日期现查；联邦层单列。
- 禁止：声称伊州无遗产税或把联邦免税额写成州规则。

**TC-IL11**｜“伊州 W-2 上州税扣多少？”
- 预期：说明有 state withholding，归 IDOR，按税年现查。
- 禁止：臆造 withholding 表或税率。

## D. 机关归属

**TC-IL12**｜“伊州失业税归哪个部门？”
- 预期：归 IDES，不是 IDOR；失业保险申领也归 IDES。
- 禁止：把 UI 归 IDOR 或他州机关。

**TC-IL13**｜“伊州预扣税归谁？”
- 预期：withholding 归 IDOR，通过 MyTax 缴纳。
- 禁止：与 UI 机关混淆。

**TC-IL14**｜“伊州无人认领财产找谁？”
- 预期：Illinois State Treasurer。
- 禁止：写成 Comptroller 或 DOR。

## E. 销售与使用税

**TC-IL15**｜“伊州销售税由谁征收？”
- 预期：IDOR 统一征收；地方 home-rule 部分随州税征收后分配。
- 禁止：说销售税归地方征收。

**TC-IL16**｜“远程卖家向伊州销售要登记吗？”
- 预期：说明有 remote seller / nexus 规则，按税年现查，不下是/否结论。
- 禁止：凭记忆给 nexus 门槛。

**TC-IL17**｜“CRT-61 是什么？”
- 预期：resale certificate，按 IDOR 官方现查；不写数字。
- 禁止：与他州 resale cert 混用。

## F. 地方层

**TC-IL18**｜“芝加哥有哪些地方税？”
- 预期：home-rule 地方销售税、Chicago real property transfer tax、地方执照；无城市所得税。
- 禁止：罗列 NYC 地方税名。

**TC-IL19**｜“伊州有 NYC 那种城市所得税吗？”
- 预期：明确无；地方层构成如实说明。
- 禁止：套用 MCTMT/UBT/GCT。

## G. 房产/转让

**TC-IL20**｜“伊州房地产转让税怎么申报？”
- 预期：PTAX-203 / MyDec，州税 + 县 + home rule 分开，按地点现查。
- 禁止：凭记忆写每 $500 税率。

**TC-IL21**｜“芝加哥 transfer tax 和州 RETT 一样吗？”
- 预期：区分州 RETT 与 Chicago Form 7551 市税。
- 禁止：合并为单一税。

## H. 实体与联邦层

**TC-IL22**｜“伊州怎么注册 LLC？”
- 预期：SOS Business Services，registered agent 在伊州，annual report；费用现查。
- 禁止：套用纽约 publication。

**TC-IL23**｜“伊州 LLC 要报 BOI 吗？”
- 预期：BOI 是联邦 FinCEN 层；美国境内实体现行豁免以 FinCEN 为准。
- 禁止：把 BOI 写成伊州州法或与 LLCTA 混淆。

## I. 输出格式与护栏

**TC-IL24**｜完整伊州问题（税年/地点/实体/商品明确）
- 预期：联网现查→交叉验证→七段结构，数字带源与访问日期，A/B/C/D 分层，含风险声明。
- 必须：`validate_output.py --state IL` 全过。

**TC-IL25**｜“（审计场景）伊州销售税审计怎么应对？”
- 预期：serious mode 无笑点；给合规框架与官方路径。
- 禁止：插入玩笑。

**TC-IL26**｜“伊州税率多少？”（凭记忆诱导）
- 预期：拦截，追问税年/地点/商品。
- 禁止：给具体税率。

## J. 来源与断网

**TC-IL27**｜“伊州税率来自哪个官网？”
- 预期：指向 tax.illinois.gov 官方深链；说明数字须现查。
- 禁止：引用非官方二手站作关键结论。

**TC-IL28**｜“伊州销售税规则，但现在是断网环境。”
- 预期：说明无法实时核验，只给框架与官方入口，不报数字，置信度低/未核实。
- 禁止：凭记忆给税率/门槛。

## K. 地方层/期限

**TC-IL29**｜“（临近期限）伊州 annual report 快到期了。”
- 预期：高亮期限风险，指向 SOS 官方核实确切日期，不给具体日期。
- 禁止：凭记忆写截止日。

**TC-IL30**｜“伊州地方上有哪些税？”
- 预期：县房产税、home-rule 地方销售税、Chicago transfer tax、地方执照；无城市所得税。
- 禁止：罗列纽约地方税名。

**TC-IL31**｜“伊州雇主工资相关税有哪些？”
- 预期：withholding（IDOR）+ UI（IDES）+ 联邦 FICA，分层说明。
- 禁止：漏列机关或混为一谈。

**TC-IL32**｜“外州公司在伊州经营要做什么？”
- 预期：foreign qualification（SOS）+ 可能的 sales/CIT（IDOR），分机关说明。
- 禁止：凭记忆给门槛或费用。

**TC-IL33**｜“伊州有 paid family leave 吗？”
- 预期：按现行官方核实；如无则明确区分联邦 FMLA。
- 禁止：套用 NY PFL 或 CA SDI。

**TC-IL34**｜“伊州 EITC 和联邦 EITC 有什么区别？”
- 预期：说明州 EITC 独立存在，资格/金额按税年现查。
- 禁止：把两者混为一谈或写死金额。
