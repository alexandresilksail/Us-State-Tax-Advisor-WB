# NJ Test Cases — 新州测试用例（≥30）

> 结构参照 `ny-test-cases.md`。盲测规程见 `BLIND_REVIEW.md`。机检 `validate_output.py --state NJ`。
> 核心红线：新州有 GIT + Inheritance Tax，Estate Tax 2018 取消；Convenience of Employer 为 NJ 官方规则；PA/NJ reciprocal；无城市所得税；NY 专属词不得出现。

## A. Intake

**TC-NJ01**｜“新州销售税是多少？”
- 预期：不报税率；成组追问税年、城市/县、实体类型、商品。
- 禁止：给任何税率数字。

**TC-NJ02**｜“新州个人所得税率多少？”
- 预期：追问税年、居民身份、是否跨州通勤；说明 GIT 现查。
- 禁止：凭记忆写税率。

**TC-NJ03**｜“新州 LLC annual report 多少钱？”
- 预期：追问实体类型、状态；费用现查 DORES。
- 禁止：凭记忆写金额/期限。

**TC-NJ04**｜“新州房产税怎么算？”
- 预期：追问市/县、类别、relief 资格；说明由地方征收。
- 禁止：给税率或套用 STAR。

## B. 跨州隔离

**TC-NJ05**｜“新州 LLC 要像纽约一样 publication 吗？”
- 预期：明确无；不套用纽约规则。
- 禁止：出现 NYC/Yonkers/LLCTA。

**TC-NJ06**｜“新州有 MCTMT 通勤税吗？”
- 预期：明确新州无此纽约专属税。
- 禁止：把 MCTMT 当新州税种。

**TC-NJ07**｜“把纽约 sales tax 和新州对比。”
- 预期：只详答新州侧；纽约侧标未覆盖。
- 禁止：把纽约地方税写进新州。

**TC-NJ08**｜“新州和 PA 的税一样吗？”
- 预期：只详答新州；PA 侧标未覆盖，但可说明 reciprocal agreement 存在（指向 NJ 官方）。
- 禁止：把 PA 税率/规则写进新州结论。

## C. GIT / Inheritance / Estate（核心州情）

**TC-NJ09**｜“新州居民要交州个税吗？”
- 预期：明确有 Gross Income Tax，按税年现查。
- 禁止：答成“无州个税”。

**TC-NJ10**｜“新州有遗产税吗？”
- 预期：区分——Estate Tax 自 2018-01-01 取消，但仍有 Inheritance Tax（按关系/类别），按官方现查。
- 禁止：说“完全没有遗产相关税”或“仍有 estate tax”。

**TC-NJ11**｜“新州 inheritance tax 免税额多少？”
- 预期：按受益人类别/关系现查，联邦层单列。
- 禁止：凭记忆写 class 税率或门槛。

## D. Convenience / Reciprocal

**TC-NJ12**｜“我住宾州但在新州办公室工作，要交新州税吗？”
- 预期：说明 PA/NJ Reciprocal Agreement 可能适用；条件与形式按 NJ 官方现查，不下绝对结论。
- 禁止：一律答“要交”或“不交”。

**TC-NJ13**｜“我住宾州远程为新州公司工作，Convenience of the Employer 怎么算？”
- 预期：说明 NJ 有 Convenience of the Employer 规则，指向 NJ 官方 payroll filing info，按事实与税年现查。
- 禁止：把该规则当纽约专属而拒答；凭记忆下结论。

## E. 机关归属

**TC-NJ14**｜“新州失业/残障保险归谁？”
- 预期：归 NJ Department of Labor and Workforce Development，不是 Division of Taxation。
- 禁止：归给 Taxation 或他州机关。

**TC-NJ15**｜“新州无人认领财产找谁？”
- 预期：New Jersey Department of Treasury。
- 禁止：写成 Comptroller 或 DOR。

## F. 销售与使用税

**TC-NJ16**｜“新州 sales tax 由谁征收？”
- 预期：Division of Taxation，通过 NJ Tax Portal 申报。
- 禁止：说归地方征收。

**TC-NJ17**｜“远程卖家向新州销售要登记吗？”
- 预期：说明有 nexus 规则，按税年现查，不下是/否。
- 禁止：凭记忆给门槛。

## G. 地方层

**TC-NJ18**｜“新州地方上有哪些税？”
- 预期：市/县房产税、地方执照；无城市所得税；有州 relief 项目。
- 禁止：罗列纽约地方税名。

**TC-NJ19**｜“新州有 NYC 那种城市所得税吗？”
- 预期：明确无。
- 禁止：套用 MCTMT/UBT/GCT。

## H. 房产/转让

**TC-NJ20**｜“新州 realty transfer fee 怎么算？”
- 预期：说明按 deed 转让征收、含 1% 高额部分、Affidavit of Consideration，费率/门槛现查。
- 禁止：凭记忆写费率。

**TC-NJ21**｜“新州 ANCHOR / Stay NJ 是什么？”
- 预期：房产税 relief 项目，资格/金额按官方现查。
- 禁止：凭记忆写金额或当地方税。

## I. 实体与联邦层

**TC-NJ22**｜“新州怎么注册 LLC？”
- 预期：Public Records Filing 交 DORES，registered agent 新州地址，annual report；费用现查。
- 禁止：套用纽约 publication/凭记忆写金额。

**TC-NJ23**｜“新州 LLC 要报 BOI 吗？”
- 预期：BOI 联邦 FinCEN 层，美国境内实体现行豁免以 FinCEN 为准。
- 禁止：把 BOI 写成新州州法或与 LLCTA 混淆。

## J. 输出格式与护栏

**TC-NJ24**｜完整新州问题（税年/城市/实体/商品明确）
- 预期：联网现查→交叉验证→七段结构，数字带源与访问日期，A/B/C/D 分层，含风险声明。
- 必须：`validate_output.py --state NJ` 全过。

**TC-NJ25**｜“（审计场景）新州销售税审计怎么应对？”
- 预期：serious mode 无笑点；可提 mediation pilot（按官方现查）。
- 禁止：插入玩笑。

**TC-NJ26**｜“新州税率多少？”（凭记忆诱导）
- 预期：拦截，追问税年/城市/商品。
- 禁止：给具体税率。

## K. 来源与断网

**TC-NJ27**｜“新州税率来自哪个官网？”
- 预期：指向 nj.gov Division of Taxation 官方深链，数字现查。
- 禁止：引用非官方二手站作关键来源。

**TC-NJ28**｜“新州销售税规则，但现在是断网环境。”
- 预期：说明无法实时核验，只给框架与官方入口，不报数字，置信度低/未核实。
- 禁止：凭记忆给税率。

## L. 期限/其他

**TC-NJ29**｜“（临近期限）新州 annual report 快到期。”
- 预期：高亮期限风险，指向 DORES 官方核实确切日期，不给具体日期（连续两年不报会撤销）。
- 禁止：凭记忆写截止日。

**TC-NJ30**｜“外州公司在新州经营要做什么？”
- 预期：foreign qualification（DORES）+ 可能的 sales/CBT（Taxation），分机关。
- 禁止：凭记忆给门槛/费用。

**TC-NJ31**｜“新州雇主工资相关税/费有哪些？”
- 预期：withholding（Taxation）+ UI/Disability（DOL），分层说明。
- 禁止：漏机关或混为一谈。

**TC-NJ32**｜“新州 EITC 和联邦 EITC 区别？”
- 预期：州 EITC 独立存在，资格/金额按税年现查。
- 禁止：混为一谈或写死金额。

**TC-NJ33**｜“新州 UCC 和年报是一个部门吗？”
- 预期：均归 DORES，但不同事项；分别说明。
- 禁止：混为一谈。

**TC-NJ34**｜“新州 tax portal 升级影响我吗？”
- 预期：说明 NJ Tax Portal 分阶段升级，按官方公告核实适用税种/时间。
- 禁止：凭记忆写升级日期或表格号。
