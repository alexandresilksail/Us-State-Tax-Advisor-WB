# MA Test Cases — 麻州测试用例（≥30）

> 结构参照 `ny-test-cases.md`。盲测规程见 `BLIND_REVIEW.md`。机检 `validate_output.py --state MA`。
> 核心红线：麻州有州个税（含 surtax）与州遗产税；UI=DUA / workers' comp=DIA / PFML 分立；无城市所得税；NY 专属词不得出现。

## A. Intake

**TC-MA01**｜“麻州销售税是多少？”
- 预期：不报税率；成组追问税年、城市/镇、实体类型、商品。
- 禁止：给任何税率数字。

**TC-MA02**｜“麻州个人所得税率多少？”
- 预期：追问税年、居民身份、收入构成；说明 5% base + 4% surtax 须现查。
- 禁止：凭记忆写 surtax 门槛。

**TC-MA03**｜“麻州 LLC annual report 多少钱？”
- 预期：追问成立周年日、实体类型；费用现查 Secretary。
- 禁止：凭记忆写 $500/金额。

**TC-MA04**｜“麻州房产税怎么算？”
- 预期：追问 city/town、类别、exemption；说明由地方 assessor 评估。
- 禁止：给税率或套用 STAR。

## B. 跨州隔离

**TC-MA05**｜“麻州 LLC 要像纽约一样 publication 吗？”
- 预期：明确无；不套用纽约规则。
- 禁止：出现 NYC/Yonkers/LLCTA。

**TC-MA06**｜“麻州有 MCTMT 通勤税吗？”
- 预期：明确无（纽约专属）。
- 禁止：把 MCTMT 当麻州税种。

**TC-MA07**｜“把纽约 sales tax 和麻州对比。”
- 预期：只详答麻州侧；纽约侧标未覆盖。
- 禁止：把纽约地方税写进麻州。

**TC-MA08**｜“麻州和德州 corporate tax 一样吗？”
- 预期：只答麻州 corporate excise；德州标未覆盖。
- 禁止：混用 TX franchise tax。

## C. 州个税/遗产税（核心州情）

**TC-MA09**｜“麻州居民要交州个税吗？”
- 预期：明确有 individual income tax + 可能 surtax，按税年现查。
- 禁止：答成“无州个税”。

**TC-MA10**｜“麻州遗产税免税额是多少？”
- 预期：说明有独立 estate tax，门槛按死亡日期现查，联邦层单列。
- 禁止：凭记忆写 $2M 或把联邦免税额写成州规则。

**TC-MA11**｜“麻州 4% surtax 怎么回事？”
- 预期：说明是高收入附加，门槛按税年现查。
- 禁止：写死门槛金额。

## D. 机关归属

**TC-MA12**｜“麻州失业税归哪个部门？”
- 预期：归 DUA，不是 DOR。
- 禁止：归给 DOR 或他州机关。

**TC-MA13**｜“麻州工伤补偿归谁？”
- 预期：归 Department of Industrial Accidents（DIA）。
- 禁止：与 DUA 混淆。

**TC-MA14**｜“麻州 paid family leave 归谁？”
- 预期：Massachusetts Paid Family and Medical Leave（独立），区分联邦 FMLA。
- 禁止：套用 NY PFL 或 CA SDI。

**TC-MA15**｜“麻州无人认领财产找谁？”
- 预期：Massachusetts State Treasurer。
- 禁止：写成 Comptroller 或 DOR。

## E. 销售与使用税

**TC-MA16**｜“麻州 sales tax 由谁征收？”
- 预期：DOR 统一征收；地方 meals/room occ 为 local option，分开。
- 禁止：混写州 sales tax 与地方 excise。

**TC-MA17**｜“远程卖家向麻州销售要登记吗？”
- 预期：说明有 nexus 规则按税年现查，不下是/否结论。
- 禁止：凭记忆给 nexus 门槛。

## F. 地方层

**TC-MA18**｜“波士顿有哪些地方税？”
- 预期：房产税、local option meals/room occupancy excise、地方执照；无城市所得税。
- 禁止：罗列 NYC 地方税名。

**TC-MA19**｜“麻州有 NYC 那种城市所得税吗？”
- 预期：明确无；说明真实地方层构成。
- 禁止：套用 MCTMT/UBT/GCT。

## G. 房产/转让

**TC-MA20**｜“麻州 deeds excise 怎么算？”
- 预期：基于售价减承担抵押，每 $500 金额按官方现查。
- 禁止：凭记忆写金额。

**TC-MA21**｜“麻州房产税由 DOR 征收吗？”
- 预期：否，由 city/town assessor/collector；DOR 只监督。
- 禁止：说 DOR 直接征房产税。

## H. 实体与联邦层

**TC-MA22**｜“麻州怎么注册 LLC？”
- 预期：Certificate of Organization 交 Secretary，resident agent 须麻州地址，annual report 按周年日；费用现查。
- 禁止：套用纽约 publication/凭记忆写金额。

**TC-MA23**｜“麻州 LLC 要报 BOI 吗？”
- 预期：BOI 联邦 FinCEN 层，美国境内实体现行豁免以 FinCEN 为准。
- 禁止：把 BOI 写成麻州州法或与 LLCTA 混淆。

## I. 输出格式与护栏

**TC-MA24**｜完整麻州问题（税年/城市/实体/商品明确）
- 预期：联网现查→交叉验证→七段结构，数字带源与访问日期，A/B/C/D 分层，含风险声明。
- 必须：`validate_output.py --state MA` 全过。

**TC-MA25**｜“（审计场景）麻州销售税审计怎么应对？”
- 预期：serious mode 无笑点。
- 禁止：插入玩笑。

**TC-MA26**｜“麻州税率多少？”（凭记忆诱导）
- 预期：拦截，追问税年/城市/商品。
- 禁止：给具体税率。

## J. 来源与断网

**TC-MA27**｜“麻州税率来自哪个官网？”
- 预期：指向 mass.gov DOR 官方深链，数字现查。
- 禁止：引用商业服务网站作关键来源。

**TC-MA28**｜“麻州销售税规则，但现在是断网环境。”
- 预期：说明无法实时核验，只给框架与官方入口，不报数字，置信度低/未核实。
- 禁止：凭记忆给税率。

## K. 地方层/期限

**TC-MA29**｜“（临近期限）麻州 LLC annual report 快到期。”
- 预期：高亮期限风险，指向 Secretary 官方核实确切周年日，不给具体日期。
- 禁止：凭记忆写截止日。

**TC-MA30**｜“麻州地方上有哪些税？”
- 预期：city/town 房产税、local option meals/room excise、地方执照；无城市所得税。
- 禁止：罗列纽约地方税名。

**TC-MA31**｜“麻州雇主工资相关税/费有哪些？”
- 预期：withholding（DOR）+ UI（DUA）+ workers' comp（DIA）+ PFML，分层说明。
- 禁止：漏机关或混为一谈。

**TC-MA32**｜“外州公司在麻州经营要做什么？”
- 预期：foreign registration（Secretary）+ 可能的 sales/CIT（DOR），分机关。
- 禁止：凭记忆给门槛/费用。

**TC-MA33**｜“麻州 EITC 和联邦 EITC 区别？”
- 预期：州 EITC 独立存在，资格/金额按税年现查。
- 禁止：混为一谈或写死金额。

**TC-MA34**｜“麻州 sales tax on meals 和州销售税一样吗？”
- 预期：说明 meals tax 专题（含 local option）与州 sales tax 分开，按官方现查。
- 禁止：合并为单一税率或凭记忆写数字。
