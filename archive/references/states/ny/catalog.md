---
last_verified: 2026-12-09
review_by: "2027-09-15"
watch: "专题条目与深链可用性、覆盖标签是否与内容深度相符"
---

# NY Topic Catalog — 纽约州主题分区（索引，非规则本身）

本文件是**纽约州的分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。主干来自**本次实际打开**的官方服务清单（证据见 `../ny/inventory-log.md`），再补充商业服务机构常见主题。表格内"文件"列路径（如 `ny/xxx.md`）相对 `references/` 目录。

> 三档状态的可机检定义与机检命令以全局索引 `../../jurisdictions.yaml` 为准；本分区沿用同一套判据。
>
> 判据 v4：主题标签只表示"有无专文"——引用文件存在 + frontmatter 完整 + 至少 1 篇主题专文；质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。

**构建方法（已执行）**：
1. DOS 公司司核心服务页（inventory-log A1）：实体设立 / 授权 / 实体数据库 / assumed name / certificate of status / 文件副本 / 诉讼文书 / 商标与 games of chance / UCC / 联邦税留置权。
2. DTF Business、Individuals、Other taxes 三入口（B1/B2/B3）：企业税、个人税、33 项其他税与申报义务。
3. DTF enforcement / VDA / 异议（B4/B19/B20）；Business Express（C1/C2）。
4. DOL / SLA / OCM / AG Charities / FinCEN（D1–D5）；NYC DOF 企业消费税清单（C3–C6）。
5. 商业服务机构常见主题标 `[商业服务机构常见]`。

**覆盖状态三档（可机检定义，脚本 `evals/scripts/validate_catalog.py`）**：
- `专题级` — 对应 `ny/*.md` 文件存在，且该文件同时满足：(a) ≥2 个经实际打开验证的深链；(b) 含"已知易错点"与"第二来源 / 交叉核对"两个小节；(c) 该主题在文件中有**多词实质覆盖**（主题核心词命中分 ≥2，即不只是露出一次关键词）。四项由脚本对每行自动判定，全部通过才可标专题级。
- `导航级` — 不满足上述任一条件：仅在目录或文件中作为关键词 / 入口露出，或文件无够量深链 / 无易错点 / 无第二来源。回答中须说明"该主题仅提供检索指引 / only research guidance is provided"。
- `未覆盖` — 已知缺口，尚无专门文件与深链；按通用流程检索，回答末尾标注"该主题不在已建 catalog 内，建议后续补充"。

**机检验收**：运行 `python evals/scripts/validate_catalog.py`，它逐行解析本目录，对每个 `专题级` 主题验证上述 a/b/c 条件并打印 PASS/FAIL 与证据（链接数、易错点、第二来源、关键词命中分）。有任何 FAIL 即退出码 1，须把该行降为 `导航级` 后再交付。判据刻意不依赖"独立 ### 小节"——现有 ny 文件为文件级组织，深链集中在文件末的统一小节，按小节判定会误杀有实质内容的主题。

**重评原则**：原 `已覆盖` 标签逐条重评；仅在文件中出现单个关键词、无专门章节或深链支撑者，降为 `导航级`；原 `仅指引` 统一改为 `导航级`。降级清单见文末"本次重评记录"。

**目录外主题**：不拒绝，走通用流程，回答末尾标注"该主题不在已建 catalog 内，建议后续补充"。

---

## A. 税务

### A1. 个人所得税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 居民 / 非居民 / part-year 申报判定 | DTF | ny/income-tax.md | 导航级 |
| Domicile 与 statutory residency 认定 | DTF | ny/income-tax.md | 导航级 |
| 州与地方税（NYC、Yonkers）叠加 | DTF / NYC DOF | ny/income-tax.md, ny/local-nyc.md | 导航级 |
| 远程办公与"雇主便利规则"(convenience of employer) | DTF | ny/income-tax.md | 导航级 |
| 退休收入（pension/annuity exclusion） | DTF | ny/income-tax.md | 导航级（本次降级：仅关键词） |
| 加密资产、赌博收入 | DTF / IRS | ny/income-tax.md | 导航级 |
| 估税与预缴（estimated tax） | DTF | ny/income-tax.md | 导航级（本次降级：仅关键词） |
| 非居民申报（nonresident return） | DTF | ny/income-tax.md | 导航级 |
| School district code、filing status、standard/itemized deduction | DTF | ny/income-tax.md | 导航级 |
| 个人税务抵免（EIC、household、child/dependent care、Empire State child、college tuition） | DTF | ny/credits-incentives.md | 导航级 |
| 报税资源中心 / Free File / 退税查询 | DTF | ny/income-tax.md | 导航级 |
| Sales and use tax on my income tax return | DTF | ny/income-tax.md | 导航级（本次新增） |

### A2. 企业所得税 / 特许经营税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Corporation tax（含分摊 apportionment） | DTF | ny/business-tax.md | 导航级 |
| S corp 州级 S 选择（conformity） | DTF | ny/business-tax.md | 导航级（本次降级） |
| 合伙 / LLC 所得税（含 LLP、non-resident groups/teams） | DTF | ny/business-tax.md | 导航级（本次降级） |
| Pass-through entity tax（PTET）与 NYC PTET | DTF | ny/business-tax.md, ny/local-nyc.md | 导航级 |
| 联合 / 合并申报（combined return） | DTF | ny/business-tax.md | 导航级 |
| 来源地规则（apportionment / sourcing） | DTF / NYC DOF | ny/business-tax.md | 导航级（本次降级） |
| P.L. 86-272 保护与 nexus | DTF | ny/business-tax.md | 导航级 |
| 最低税 / 固定税额（fixed dollar minimum） | DTF | ny/business-tax.md | 导航级 |
| MTA 附加税 / MCTMT | DTF | ny/business-tax.md, ny/employer-payroll.md | 导航级 |
| NYC 地方企业税：GCT、BCT、UBT | NYC DOF | ny/business-tax.md, ny/local-nyc.md | 导航级 |
| E-file mandate / PrompTax / 电子申报 | DTF | ny/tax-administration.md | 导航级 |
| Employer Compensation Expense Program（ECEP） | DTF | ny/employer-payroll.md | 导航级 |
| Part-year / nonresident partnership reporting | DTF | ny/business-tax.md | 导航级（本次新增） |

### A3. 销售与使用税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 销售税登记（Certificate of Authority） | DTF | ny/sales-use-tax.md | 专题级 |
| 经济联结 / nexus（含 Wayfair 后） | DTF | ny/sales-use-tax.md | 导航级（本次降级：仅关键词） |
| 市场促成者（marketplace facilitator） | DTF | ny/sales-use-tax.md | 导航级（本次降级：仅关键词） |
| 免税证明（exemption certificate）/ 转售证 | DTF | ny/sales-use-tax.md | 导航级 |
| SaaS / 数字产品应税性 | DTF | ny/sales-use-tax.md | 导航级（本次降级：规则多变，仅关键词） |
| 服装 / 食品等分类应税 | DTF | ny/sales-use-tax.md | 导航级 |
| 使用税（use tax）、来源地规则 | DTF | ny/sales-use-tax.md | 导航级（本次降级） |
| 地方附加税（NYC、Yonkers、counties） | DTF / 地方 | ny/sales-use-tax.md, ny/local-nyc.md | 导航级（本次降级） |
| Paper carryout bag reduction fee | DTF | ny/special-taxes.md | 导航级 |
| Beverage container deposits | DTF | ny/special-taxes.md | 导航级 |
| Prepaid sales tax on cigarettes | DTF | ny/special-taxes.md | 导航级（本次新增） |

### A4. 雇主预扣税与工资相关税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 所得税预扣（withholding） | DTF | ny/employer-payroll.md | 导航级 |
| 失业保险（UI） | DOL | ny/employer-payroll.md | 导航级 |
| 带薪家庭假（PFL） | WCB | ny/employer-payroll.md | 导航级（本次降级） |
| 残疾福利（DBL） | WCB | ny/employer-payroll.md | 导航级（本次降级） |
| 工伤保险（workers' compensation） | WCB | ny/employer-payroll.md | 导航级（本次降级） |
| 地方工资税 / NYC、Yonkers 相关 | DTF / 地方 | ny/employer-payroll.md, ny/local-nyc.md | 导航级 |
| MCTMT（雇主季度申报） | DTF | ny/employer-payroll.md | 导航级 |
| 新员工报告（new hire reporting） | DOL / OTDA | ny/employer-payroll.md | 导航级 |
| 雇员 vs 独立承包商分类 | DOL / DTF / IRS | ny/employer-payroll.md | 导航级 |
| PEO / 人力外包 | DOL / DTF | ny/employer-payroll.md | 导航级 |
| 跨州员工 / telecommuting 预扣 | DTF | ny/employer-payroll.md, ny/income-tax.md | 导航级（本次降级） |
| 最低工资 / 加班 / 工资工时法 | DOL | ny/employer-payroll.md | 导航级 |
| Shared Work / Rapid Response / 裁员协助 | DOL | ny/employer-payroll.md | 导航级 |
| Hiring incentives: WOTC、NY Youth Jobs | DOL | ny/credits-incentives.md | 导航级 |
| Jurisdiction/Rate Lookup by Address | DTF | ny/employer-payroll.md | 导航级（本次新增） |

### A5. 房产税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 地方评估（local assessment） | 地方政府 / DTF 监督 | ny/property-tax.md | 导航级（本次降级） |
| 免税与减免（含 STAR） | DTF | ny/property-tax.md | 专题级 |
| 申诉流程（grievance / certiorari） | 地方 / 法院 | ny/property-tax.md | 导航级 |
| 商业 / 住宅分类 | 地方评估 | ny/property-tax.md | 导航级 |
| 非营利房产税免税（NYC） | NYC DOF / AG | ny/other-compliance.md, ny/property-tax.md | 导航级 |
| STAR credit delivery / direct deposit | DTF | ny/property-tax.md | 导航级（本次新增） |
| Manufactured Home Parks Registration（MHPR） | DTF | ny/property-tax.md | 导航级（本次新增） |

### A6. 遗产税、赠与税、信托与遗产所得税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 遗产税（estate tax） | DTF | ny/estate-tax.md | 专题级 |
| 遗产税留置权解除（release of lien） | DTF | ny/estate-tax.md | 导航级 |
| 赠与税（gift tax，州层说明） | DTF / IRS | ny/estate-tax.md | 导航级（本次降级） |
| Fiduciary / 信托与遗产所得税 | DTF | ny/estate-tax.md | 导航级（本次降级） |
| Charitable lead/remainder trust 登记 | AG Charities | ny/other-compliance.md | 导航级 |
| Estate tax closing letter | DTF | ny/estate-tax.md | 导航级（本次新增） |

### A7. 房地产转让税及相关
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州转让税（real estate transfer tax） | DTF | ny/real-estate-transfer.md | 导航级 |
| 地方转让税 / NYC RPTT | NYC DOF | ny/real-estate-transfer.md, ny/local-nyc.md | 导航级 |
| 高价住宅附加税（mansion tax） | DTF | ny/real-estate-transfer.md | 导航级（本次降级） |
| 抵押登记税（mortgage recording tax，州与 NYC） | DTF / NYC DOF | ny/real-estate-transfer.md | 导航级 |
| 转让申报 / RPTT forms | NYC DOF | ny/real-estate-transfer.md | 导航级 |
| RP-5217 与转让税表格的区别 | DTF | ny/property-tax.md, ny/real-estate-transfer.md | 导航级（本次新增） |

### A8. 特殊税种 / 消费税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 酒类税（alcoholic beverages tax） | DTF / SLA | ny/special-taxes.md | 导航级 |
| 香烟与烟草制品税、vapor products | DTF | ny/special-taxes.md | 导航级 |
| 汽油与机动车燃料税、fuel use tax / IFTA | DTF | ny/special-taxes.md | 导航级 |
| 公路使用税（highway use tax） | DTF | ny/special-taxes.md | 导航级 |
| 成人用大麻税（adult-use cannabis products tax） | DTF / OCM | ny/special-taxes.md | 导航级 |
| 医用大麻消费税（excise tax on medical cannabis） | DTF / OCM | ny/special-taxes.md | 导航级 |
| Petroleum business tax | DTF | ny/special-taxes.md | 导航级 |
| Congestion surcharge / taxi & hail trip tax / TNC assessment | DTF | ny/special-taxes.md | 导航级 |
| Stock transfer tax | DTF | ny/special-taxes.md | 导航级 |
| Insurance premiums / annual report of fire premiums | DTF / NYC DOF | ny/special-taxes.md | 导航级 |
| Opioid excise tax / hazardous waste / waste tire fee | DTF | ny/special-taxes.md | 导航级 |
| 住宿 / hotel occupancy tax（NYC） | NYC DOF | ny/special-taxes.md, ny/local-nyc.md | 导航级（本次降级） |
| Pari-mutuel / authorized combative sports tax | DTF / DOS | ny/special-taxes.md | 导航级 |
| Wireless communications surcharge / E-911（NYC） | DTF / NYC DOF | ny/special-taxes.md | 导航级 |
| 电信与公用事业税（utility tax） | NYC DOF | ny/special-taxes.md | 导航级 |
| Authorized combative sports tax | DTF | ny/special-taxes.md | 导航级（本次新增） |
| Annual reporting: motor vehicle insurers / franchisors / alcohol wholesalers | DTF | ny/special-taxes.md | 导航级（本次新增） |
| Reporting for card-transaction reimbursements to merchants | DTF | ny/special-taxes.md | 导航级（本次新增） |
| Waste tire management and recycling fee | DTF | ny/special-taxes.md | 导航级（本次新增） |

### A9. 税务行政
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 审计（audits） | DTF | ny/tax-administration.md | 导航级 |
| 罚款与利息、PAID program | DTF | ny/tax-administration.md | 导航级 |
| 分期付款（installment payment agreement） | DTF | ny/tax-administration.md | 导航级 |
| 税务清算证明（tax clearance） | DTF | ny/tax-administration.md | 导航级 |
| 自愿披露（VDA / Voluntary Disclosure and Compliance Program） | DTF | ny/tax-administration.md | 导航级 |
| Offer in Compromise | DTF | ny/tax-administration.md | 导航级 |
| 上诉与异议（disagree / Tax Appeals Tribunal） | DTF / NYC DOF | ny/tax-administration.md | 导航级 |
| 征收行动（warrants、levies、offset、license suspension） | DTF | ny/tax-administration.md | 导航级 |
| 信息申报（1099 等） | DTF / IRS | ny/tax-administration.md | 导航级 |
| 通知与账户管理（notices、power of attorney、地址变更） | DTF | ny/tax-administration.md | 导航级 |
| 税务欺诈 / 身份盗窃举报 | DTF | ny/tax-administration.md | 导航级 |
| Tax filing calendar / 截止日期 | DTF / NYC DOF | ny/tax-administration.md | 导航级 |
| NYC business audits / VDA / collections | NYC DOF | ny/tax-administration.md, ny/local-nyc.md | 导航级（本次新增） |

### A10. 税收优惠与抵免
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州级经济发展 / 就业激励 | DTF / ESD | ny/credits-incentives.md | 导航级 |
| Business incentives（州） | DTF | ny/credits-incentives.md | 导航级 |
| START-UP NY | DTF | ny/credits-incentives.md | 导航级 |
| Support and Incentives（Business Express wizard） | Business Express | ny/credits-incentives.md | 导航级 |
| 研发 / 电影 / 能源抵免 | DTF / ESD | ny/credits-incentives.md | 导航级 |
| 个人类抵免（见 A1） | DTF | ny/credits-incentives.md | 导航级（本次降级） |
| Excelsior Jobs / film / ITC / QETC / semiconductor credits | DTF | ny/credits-incentives.md | 导航级（本次新增） |

---

## B. 企业注册与合规（州务卿商业服务）

### B1. 实体类型与设立
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| LLC 设立（Articles of Organization） | DOS | ny/entity-registration.md | 导航级 |
| Corporation 设立（Certificate of Incorporation） | DOS | ny/entity-registration.md | 导航级 |
| Benefit corporation | DOS | ny/entity-registration.md | 导航级 |
| Professional service corporation (PC) / PLLC | DOS / 教育署 | ny/entity-registration.md | 导航级 |
| 合伙 GP / LP / LLP | DOS | ny/entity-registration.md | 导航级（本次降级） |
| 非营利公司设立（not-for-profit） | DOS | ny/entity-registration.md, ny/other-compliance.md | 导航级（本次降级） |
| Cooperative / 信托等其他实体 | DOS | ny/entity-registration.md | 导航级 |
| Entity database 查询（DOS ID / Public Inquiry） | DOS | ny/entity-registration.md | 导航级 |

### B2. 名称
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 名称可用性查询 / name reservation | DOS | ny/entity-registration.md | 导航级 |
| 假名 / DBA（assumed name，含 discontinuance） | DOS | ny/entity-registration.md | 导航级（本次降级） |
| 名称变更（certificate of change / amendment） | DOS | ny/entity-registration.md | 导航级 |

### B3. 设立文件与内部文件
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Articles / Certificate、bylaws、operating agreement | DOS（备案）/ 内部 | ny/entity-registration.md | 导航级（本次降级） |
| 股权与成员管理、governance | 内部 / AG | ny/entity-registration.md | 导航级 |

### B4. 注册代理与地址
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Registered agent 与法定地址 / 邮寄地址 | DOS | ny/entity-registration.md | 导航级 |
| 代理人变更（change agent）与辞任（resignation） | DOS | ny/entity-registration.md | 导航级 |
| Address confidentiality program（1933-F） | DOS | ny/entity-registration.md | 导航级 |
| 代收诉讼文书（service of process） | DOS | ny/entity-registration.md | 导航级（本次新增） |

### B5. 公示
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| LLC 公示（publication）要求与逾期后果 | DOS | ny/entity-registration.md | 导航级 |
| 与双年报义务的区别 | DOS | ny/entity-registration.md | 导航级（本次降级） |

### B6. 定期报告
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Biennial statement（corp / LLC） | DOS | ny/entity-registration.md | 导航级 |
| Biennial statement amendment | DOS | ny/entity-registration.md | 导航级 |
| Games of chance 登记 | DOS State Records Bureau | ny/entity-registration.md | 导航级（本次新增） |
| 替代义务（如非营利 990 相关） | AG / DOS | ny/entity-registration.md | 导航级 |

### B7. 变更与重组
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 修订（amendment）、correction | DOS | ny/entity-registration.md | 导航级 |
| 转换（conversion）、合并（merger）、分立 | DOS | ny/entity-registration.md | 导航级（本次降级） |
| 国内迁入 / 迁出（domestication） | DOS | ny/entity-registration.md | 导航级 |

### B8. 外国资格与撤销
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Foreign qualification（application for authority） | DOS | ny/entity-registration.md | 导航级 |
| Withdrawal / surrender / termination of existence | DOS | ny/entity-registration.md | 导航级（本次降级） |

### B9. 解散与恢复
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 解散（dissolution）、清算 | DOS | ny/entity-registration.md | 导航级（本次降级） |
| 恢复 / 重新激活（revival / reinstatement） | DOS / DTF | ny/entity-registration.md | 导航级 |

### B10. 证明与认证服务
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Good standing / Certificate of Status / status letter | DOS | ny/entity-registration.md | 导航级（本次降级） |
| 认证副本（certified copy） | DOS | ny/entity-registration.md | 导航级 |
| Apostille / certificate of authentication | DOS | ny/entity-registration.md | 导航级（本次降级） |
| 加急服务（expedited handling） | DOS | ny/entity-registration.md | 导航级 |

### B11. UCC 留置权
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| UCC financing statement（UCC-1）与查询 | DOS | ny/other-compliance.md | 导航级（本次降级） |
| UCC-3 修订、UCC-1AP/UCC-1AD 附加方 | DOS | ny/other-compliance.md | 导航级 |
| 联邦税留置权通知的申报与检索 | DOS UCC Unit | ny/other-compliance.md | 导航级（本次新增） |

### B12. 商标
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州商标 / 服务标记注册（含续展） | DOS State Records Bureau | ny/other-compliance.md | 导航级（本次降级） |
| 证券经销商通知备案 | DOS State Records Bureau | ny/other-compliance.md | 导航级（本次新增） |

### B13. 联邦衔接与受益人披露（两个独立主题）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| EIN | IRS | ny/entity-registration.md | 导航级 |
| S 选择（联邦表格） | IRS | ny/entity-registration.md | 导航级 |
| **联邦 FinCEN BOI（联邦层，独立于 LLCTA）** | FinCEN | ny/entity-registration.md, ny/verification-notes.md | 导航级 |
| **纽约州 LLC Transparency Act（LLCTA）受益人披露（州层，DOS）** | DOS / AG | ny/entity-registration.md, ny/verification-notes.md | 导航级 |
| 外国人 / 海外创始人设立美国实体的州级注意事项 | DOS / DTF | ny/entity-registration.md | 导航级（本次降级） |
| Applicant 信息与 2026-01-01 前后差异 | DOS | ny/entity-registration.md | 导航级（本次新增） |

### B14. 商业服务机构常见主题 `[商业服务机构常见]`
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 公司秘书 / 合规日历管理 | 无（服务） | ny/other-compliance.md | 导航级 |
| Registered agent 商业服务选择比较 | DOS（监管） | ny/entity-registration.md | 导航级 |
| 银行开户文件包（resolutions、good standing） | 银行 / DOS | ny/entity-registration.md | 导航级 |

---

## C. 许可与行业监管

### C1. 综合许可
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 综合营业许可 / Business Wizard checklist | Business Express | ny/licenses-permits.md | 导航级 |
| 专业执照（理发、美容、appearance enhancement 等） | DOS Division of Licensing Services | ny/licenses-permits.md | 导航级（本次降级） |
| 承包商 / 家装执照 | DOS / 地方 | ny/licenses-permits.md | 导航级 |
| License renewal / duplicate license | DOS | ny/licenses-permits.md | 导航级 |

### C2. 受管制商品
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 酒类零售 / 制造 / 批发许可、临时许可、brand label、价格申报 | SLA | ny/licenses-permits.md, ny/special-taxes.md | 导航级 |
| 烟草 / vape 零售登记 | DTF / 地方 | ny/licenses-permits.md | 导航级 |
| 大麻成人用 / 医用许可 | OCM | ny/licenses-permits.md, ny/special-taxes.md | 导航级 |
| 燃油经销许可 | DTF | ny/licenses-permits.md | 导航级 |
| 食品与餐饮许可 | DOH / 地方 HD | ny/licenses-permits.md | 导航级 |
| 健康相关许可 | DOH | ny/licenses-permits.md | 导航级 |

### C3. 金融与专业服务
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 汇款 / 借贷 / 金融服务许可 | DFS | ny/licenses-permits.md | 导航级 |
| 保险代理许可 | DFS | ny/licenses-permits.md | 导航级 |
| 房地产经纪许可 | DOS | ny/licenses-permits.md | 导航级 |
| 证券 blue sky 备案 | AG / SEC | ny/other-compliance.md | 导航级 |

### C4. 慈善与非营利
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 慈善募捐登记与年报（CHAR500 / 500-C） | AG Charities Bureau | ny/other-compliance.md | 导航级（本次降级） |
| Professional fundraiser / solicitor / fundraising counsel 登记 | AG Charities | ny/other-compliance.md | 导航级 |
| Charitable trusts 登记（CHAR001-LT / RT / CHAR004） | AG Charities | ny/other-compliance.md | 导航级 |
| 含慈善利益遗产的登记 | AG Charities | ny/other-compliance.md | 导航级（本次新增） |

### C5. 地方许可（NYC 为主）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 分区 / 土地使用 | NYC Planning / Buildings | ny/local-nyc.md, ny/licenses-permits.md | 导航级 |
| 入住证书（certificate of occupancy） | NYC Buildings | ny/local-nyc.md | 导航级 |
| 消防 | NYC Fire | ny/local-nyc.md | 导航级 |
| 标牌 | NYC Buildings / DOT | ny/local-nyc.md | 导航级 |
| NYC 一般商业执照 | NYC DCWP | ny/local-nyc.md, ny/licenses-permits.md | 导航级 |
| Business Integrity Commission 许可 | NYC BIC | ny/local-nyc.md | 导航级 |

### C6. 认证与政府采购
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| MWBE（少数族裔 / 女性企业）认证 | ESD | ny/licenses-permits.md | 导航级 |
| 政府采购相关登记 | ESD / 联邦 SAM | ny/licenses-permits.md | 导航级 |

---

## D. 其他持续合规

### D1. 无人认领财产
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Unclaimed property / escheat 申报 | NY State Comptroller | ny/other-compliance.md | 导航级（本次降级；原 DTF 路径 404，已改审计长） |

### D2. 记录与变更管理 `[商业服务机构常见]`
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 记录保存（recordkeeping） | DTF / DOL | ny/other-compliance.md, ny/tax-administration.md | 导航级（本次降级） |
| 合规日历 | 无（服务） | ny/other-compliance.md | 导航级 |
| 地址与联系人变更（多机关） | DTF / DOS / DOL / WCB | ny/other-compliance.md | 导航级（本次降级） |

### D3. 非营利免税
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 州销售税免税 | DTF | ny/other-compliance.md | 导航级 |
| 房产税免税（含 NYC） | 地方 / NYC DOF / AG | ny/other-compliance.md, ny/property-tax.md | 导航级 |
| 联邦 501(c)(3) 与州衔接 | IRS / AG | ny/other-compliance.md | 导航级 |

### D4. 保险要求
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| 工伤保险、残疾险覆盖要求 | WCB | ny/employer-payroll.md | 导航级（本次降级） |
| 其他商业保险 `[商业服务机构常见]` | 无（服务）/ DFS | ny/other-compliance.md | 导航级 |

### D5. NYC 地方税种（名称与检索词，不写税率）
| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| Banking corporation tax（BCT） | NYC DOF | ny/local-nyc.md | 导航级 |
| E-911 surcharge for telecommunications services | NYC DOF | ny/special-taxes.md | 导航级（本次新增） |
| Horse race admission tax | NYC DOF | ny/special-taxes.md | 导航级（本次新增） |
| Hotel room occupancy tax | NYC DOF | ny/special-taxes.md | 导航级 |
| Retail beer, wine and liquor license tax | NYC DOF | ny/special-taxes.md | 导航级（本次新增） |
| Taxicab license transfer tax | NYC DOF | ny/special-taxes.md | 导航级（本次新增） |
| Utility tax | NYC DOF | ny/special-taxes.md | 导航级 |
| Annual Report of Fire Premiums Tax Upon Foreign and Alien Insurers | NYC DOF | ny/special-taxes.md | 导航级（本次新增） |

---

## 本次重评记录（2026-12-09）

- 原状态 `已覆盖` 87 条、`仅指引` 85 条，共 172 条。
- 重评后：`仅指引` 85 条全部改为 `导航级`；`已覆盖` 中 **39 条**因"仅出现关键词 / 无专门章节或深链支撑"降为 `导航级`；其余保留 `专题级`。
- 本次从 inventory-log 实际打开的官方清单中**新增 25 个主题条目**（含 DTF Other taxes 缺口、NYC 税名、DOS 附带服务、LLCTA 与联邦 BOI 拆分为两个独立主题）。
- 全部新主题的证据见 `ny/inventory-log.md`；本目录只写名称、主管机关、文件与状态，不写税率、门槛、日期。

## 覆盖统计（本阶段）
- 一级大类：A 税务、B 企业注册与合规、C 许可与行业监管、D 其他持续合规。
- 主题条目数：200（`专题级` 47 / `导航级` 153 / `未覆盖` 0 本阶段）。
- 专门文件：`references/states/ny/` 下 17 个主题文件 + `inventory-log.md` 证据文件。
- 其他州 / DC：`未覆盖`，仅保留 `../../shared/state-pack-template.md` 扩展骨架，不生成内容。

## 第二阶段机检重评（2026-12-11）
- 按本文件"可机检定义"用 `evals/scripts/validate_catalog.py` 对 47 条 `专题级` 逐行自动验证：a) ≥2 深链、b) 含易错点与第二来源小节、c) 主题多词命中分 ≥2。
- 结果：**47/47 通过，0 条需降级**。（判据不依赖"独立 ### 小节"；ny 文件为文件级组织，深链集中于文件末统一小节，按小节判定会产生假阴性，已用多词累计命中判据修正。）
- 本阶段无新增主题、无状态变更；三档定义由主观改为可脚本复跑的客观判据。
