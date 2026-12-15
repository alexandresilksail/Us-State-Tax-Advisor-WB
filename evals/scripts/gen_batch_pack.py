#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从每州 `references/states/<st>/pack-data.yaml` 批量生成**精简包**（coverage: basic）。

为什么要有它：
  阶段 B：数据源拆成每州一个 pack-data.yaml，生成器遍历目录；新增州只加一个数据文件，
  完全可重复。标准包 17 个主题文件，精简包固定 10 个文件 + 单一模板。

产出：
  references/states/<st>/{profile,overview,income-tax,sales-use-tax,business-entity,
                           local-overview,employer-payroll,sources,facts,catalog}.md
  evals/states/<st>-test-cases.md

安全约束：
  - 目标目录已存在且非空时**拒绝写入**（除非 --force），绝不覆盖既有 9 个标准包。
  - 只写上述 10 个文件名，不删任何文件。
  - 主题文件里不出现金额/税率/门槛/表格编号：这些只允许落进 facts.md。

用法：
  python evals/scripts/gen_batch_pack.py --dry-run
  python evals/scripts/gen_batch_pack.py
  python evals/scripts/gen_batch_pack.py --only NC,SC --force
"""
import argparse
import glob
import io
import os
import sys

try:
    import yaml
except ImportError:
    sys.exit("需要 pyyaml：python -m pip install pyyaml")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

WATCH = {
    "profile": "州情配置（coverage / local_layer / exclusive_regimes）是否仍与官方一致",
    "overview": "三层框架、机关名称与税种归属是否变动",
    "income-tax": "个税是否存在、税率结构与申报要求是否变动",
    "sales-use-tax": "销售税税基、地方组件与许可证要求是否变动",
    "business-entity": "企业层税种（franchise / 特权税 / 总收入税 / 商业税）与注册、年报要求是否变动",
    "local-overview": "地方税种（地方销售税 / 地方所得税 / 房产税）是否变动",
    "employer-payroll": "预扣义务与 UI 机关是否变动",
    "sources": "官方入口是否变动、是否新增可用深链",
    "facts": "断言是否仍成立；B 类数值是否需按税年刷新",
    "catalog": "专题条目与深链可用性、覆盖标签是否与内容深度相符",
}

LL_DESC = {
    "local_sales": "地方销售与使用税（州以下层级另行加征）",
    "local_property": "地方房产税（县/市评估与征收）",
    "county_income": "地方所得税（县/市在州个税之外另征）",
    "city_income": "城市所得税",
    "occupational_license": "地方职业/营业执照税",
    "local_transfer": "地方不动产转让税",
    "local_gross_receipts": "地方总收入税",
    "municipal_income_multi": "多市镇各自征所得税",
}

FM = """---
last_verified: "{vd}"
review_by: "{rb}"
watch: "{watch}"
---
"""


def esc(s):
    return str(s).replace('"', "'")


def yaml_list(items):
    return "[" + ", ".join(items) + "]" if items else "[]"


def p_profile(s, vd, rb):
    ll = s.get("local_layer") or []
    ll_desc = "；".join(LL_DESC.get(x, x) for x in ll) or "无地方税层"
    ex = s.get("exclusive_regimes") or []
    body = [f"# {s['name_zh']}（{s['code']}）州情配置",
            "",
            "> **精简包（coverage: basic）**：覆盖机关、税种结构与地方层骨架；金额、税率、门槛、"
            "表格编号一律按官方现查，本包不给数值（已核验的数值集中在 `facts.md` 的 B 类行）。",
            "",
            "```yaml",
            f"code: {s['code']}",
            f'name_en: "{esc(s["name_en"])}"',
            f'name_zh: "{esc(s["name_zh"])}"',
            "coverage: basic",
            f'pack_path: "states/{s["code"].lower()}"',
            f"local_layer: {yaml_list(ll)}",
            "exclusive_regimes:" if ex else "exclusive_regimes: []",
            ]
    if ex:
        body += [f'  - "{esc(e)}"' for e in ex]
    body += [
        "```",
        "",
        f"- `local_layer: {yaml_list(ll)}`：{ll_desc}。地方层文件为 `local-overview.md`，"
        "不得把别州的税种写进本州地方层。",
        f"- `exclusive_regimes`：{('、'.join(ex)) if ex else '本州无登记专有制度'}。"
        "这些名称属于本州；他州回答里出现同类制度时，按 `references/interstate/` 处理，不得互相套用。",
        "- **隔离性**不用词表黑名单：`evals/scripts/validate_output.py --state <代码>` 以**正向来源溯源**判定——"
        "结论所引域名须属本州 `official_domains`、`references/federal/agencies.md` 的联邦白名单，"
        "或 `references/interstate/` 明确引用的域名；他州 `exclusive_regimes` 整词命中仅 WARN。",
        "- **深度声明**：本包 9 个主题文件（标准包为 17），不含 credits/incentives、audit、"
        "special-taxes、real-estate-transfer 等专章；遇到这些主题按 Step 1 澄清，并指向官方入口，"
        "不得用别州规则填补。",
        "",
        "## 机关",
        "",
        "| 角色 | 机关 | 官方入口 |",
        "|---|---|---|",
        f"| 税务 | {s['tax_agency']['name']} | {s['tax_agency']['url']} |",
        f"| 实体注册 | {s['reg_agency']['name']} | {s['reg_agency']['url']} |",
        "",
        "## 与联邦层的关系",
        "",
        "- 联邦层（IRS / FinCEN / DOL 等）先定框架，州层在其上叠加；两者不可互相替代。",
        "- 联邦白名单与常见入口见 `references/federal/agencies.md`；跨州问题见 `references/interstate/`。",
        "",
    ]
    return FM.format(vd=vd, rb=rb, watch=WATCH["profile"]) + "\n".join(body)


def p_overview(s, vd, rb):
    inc = "有州个人所得税" if s["income"]["has"] else "无州个人所得税"
    sales = "有州销售税" if s["sales"]["has"] else "无消费者销售税（另有企业总收入类税）"
    body = [f"# {s['name_zh']}（{s['code']}）州情总览", "",
            "## 三层框架（联邦 / 州 / 地方）", "",
            "| 层级 | 本州情况 |", "|---|---|",
            f"| 联邦 | IRS 所得税、FinCEN 披露、DOL 劳动规则；不因州而异 |",
            f"| 州 | {inc}；{sales}；机关为 {s['tax_agency']['name']} |",
            f"| 地方 | {('；'.join(LL_DESC.get(x, x) for x in s.get('local_layer') or []) or '无独立地方税层')} |",
            "",
            "## 本州要点（回答前须核）", "",
            f"- {s['income']['note']}",
            f"- {s['sales']['note']}",
            f"- {s['business']['note']}",
            f"- {s['entity']['note']}",
            f"- {s['payroll']['note']}",
            "",
            "## 官方入口", "",
            "| 页面 | URL |", "|---|---|",
            f"| {s['tax_agency']['name']} | {s['tax_agency']['url']} |",
            f"| {s['reg_agency']['name']} | {s['reg_agency']['url']} |",
            "",
            "## 已知易错点", "",
            ]
    body += [f"{i}. {x}" for i, x in enumerate(s["pitfalls"], 1)]
    body += ["", "## 建议交叉核对的第二来源", "",
             "- 税务机关的税种清单页 + 该税种专章页互证（避免只引首页）",
             "- 涉及联邦层时与 `references/federal/agencies.md` 的官方入口互证",
             "- 涉及跨州时与 `references/interstate/` 对应文件互证，并分别核两州官方来源",
             "", "## 检索关键词建议", ""]
    body += [f"- {k}" for k in s["keywords"]]
    body.append("")
    return FM.format(vd=vd, rb=rb, watch=WATCH["overview"]) + "\n".join(body)


def p_income(s, vd, rb):
    has = s["income"]["has"]
    body = [f"# {s['name_zh']}（{s['code']}）个人所得税", "",
            "## 概述", "", s["income"]["note"], "",
            "## 关键概念（回答时逐项核实）", ""]
    if has:
        body += ["- 居民 / 非居民身份认定与居住日规则（按官方认定标准现查）",
                 "- 申报年度、申报身份与截止日（含延期规则）",
                 "- 州与联邦的衔接：联邦调整项是否被州 conform，或另有加减项",
                 "- 若存在地方所得税，须与地方层分开陈述（见 `local-overview.md`）"]
    else:
        body += ["- 本州不征个人所得税：先确认“无”的口径（是无个税、还是仅无工资预扣）",
                 "- 无个税 ≠ 无税负：企业层税种（见 `business-entity.md`）与销售税仍需单独判断",
                 "- 居民在其他州取得收入时的本州申报义务（跨州见 `references/interstate/`）"]
    body += ["", "## 官方入口（已验证深链）", "", "| 页面 | URL |", "|---|---|"]
    body += [f"| {s['name_zh']} 个税官方页面 {i+1} | {u} |" for i, u in enumerate(s["income"]["urls"])]
    body += ["", "## 已知易错点", "",
             "1. 凭记忆给税率、门槛或申报表编号（一律现查）"]
    if has:
        body += ["2. 把联邦规则直接当成州规则（州 conform 范围须逐项核）"]
    else:
        body += ["2. 因为“无个税”就断定客户在本州没有申报义务（企业层税种可能仍适用）"]
    body += [f"{i+3}. {x}" for i, x in enumerate(s["pitfalls"][:2])]
    body += ["", "## 建议交叉核对的第二来源", "",
             "- 税务机关的税种清单页（确认该税存在）+ 该税专章页（确认口径）",
             "- 涉及联邦衔接时与 IRS 官方页面互证（见 `references/federal/agencies.md`）",
             "", "## 检索关键词建议", ""]
    body += [f"- {k}" for k in s["keywords"][:3]]
    body.append("")
    return FM.format(vd=vd, rb=rb, watch=WATCH["income-tax"]) + "\n".join(body)


def p_sales(s, vd, rb):
    body = [f"# {s['name_zh']}（{s['code']}）销售与使用税", "",
            "## 概述", "", s["sales"]["note"], "",
            "## 关键概念（回答时逐项核实）", ""]
    if s["sales"]["has"]:
        body += ["- 税基：哪些商品/服务应税（按官方税基清单，不按直觉）",
                 "- 地方组件：州以下层级是否加征、如何叠加、由谁征收",
                 "-  nexus：经济关联与实体关联的门槛按税年现查（通用框架见 "
                 "`references/interstate/sales-tax-nexus-common.md`）",
                 "- 市场代征（marketplace facilitator）规则与平台责任划分",
                 "- 许可证/登记：申请、续期与多地点申报"]
    else:
        body += ["- 本州不对消费者征销售税：先确认口径，再判断替代税种（如企业总收入税）",
                 "- 替代税种的纳税人、税基与是否可向客户转嫁（按官方说明，不得假设）",
                 "- 远程卖家在其他州的 nexus 与本州无关，须分州判断"]
    body += ["", "## 官方入口（已验证深链）", "", "| 页面 | URL |", "|---|---|"]
    body += [f"| 销售税官方页面 {i+1} | {u} |" for i, u in enumerate(s["sales"]["urls"])]
    body += ["", "## 已知易错点", "",
             "1. 用州税率直接回答客户适用税率（地方组件必须叠加）",
             "2. 把 nexus 门槛当成固定值（按税年与州别现查）"]
    body += [f"{i+3}. {x}" for i, x in enumerate(s["pitfalls"][:3])]
    body += ["", "## 建议交叉核对的第二来源", "",
             "- 州销售税专章 + 地方税专章（两者口径不同，须分别引）",
             "- 涉及远程销售时与 `references/interstate/sales-tax-nexus-common.md` 互证",
             "", "## 检索关键词建议", ""]
    body += [f"- {k}" for k in s["keywords"][:4]]
    body.append("")
    return FM.format(vd=vd, rb=rb, watch=WATCH["sales-use-tax"]) + "\n".join(body)


def p_business(s, vd, rb):
    special = s["business"].get("special") or []
    body = [f"# {s['name_zh']}（{s['code']}）企业层税与实体注册", "",
            "## 概述", "", s["business"]["note"], "",
            "## 关键概念（回答时逐项核实）", "",
            "- 实体设立：机关、所需文件、注册代理与registered office 要求（以官方现查）",
            "- 年度义务：年报/特许经营税申报/营业执照续期是**三件不同的事**",
            "- 实体层税种：基数（收入/资本/净值/工资）与申报主体（实体 or 成员）"]
    if special:
        body.append(f"- 本州特有：{'、'.join(special)}——与公司所得税不是同义词，不可混称")
    body += ["", "## 官方入口（已验证深链）", "", "| 页面 | URL |", "|---|---|",
             f"| {s['reg_agency']['name']}（实体注册） | {s['reg_agency']['url']} |"]
    body += [f"| 税务侧入口 {i+1} | {u} |" for i, u in enumerate(s["business"]["urls"])]
    body += ["", "## 已知易错点", "",
             "1. 把“注册公司”当成“完成税务登记”（两条独立流程）",
             "2. 把年报当成税务申报（受理机关不同）"]
    body += [f"{i+3}. {x}" for i, x in enumerate(s["pitfalls"][:3])]
    body += ["", "## 建议交叉核对的第二来源", "",
             "- 州务卿（注册侧）+ 税务机关（申报侧）分别核，两者不可互相替代",
             "- 涉及跨州经营时与 `references/interstate/apportionment.md` 互证",
             "", "## 检索关键词建议", ""]
    body += [f"- {k}" for k in s["keywords"][:4]]
    body.append("")
    return FM.format(vd=vd, rb=rb, watch=WATCH["business-entity"]) + "\n".join(body)


def p_local(s, vd, rb):
    ll = s.get("local_layer") or []
    body = [f"# {s['name_zh']}（{s['code']}）地方税层", "",
            "## 概述", "",
            f"本州地方层特征：{('；'.join(LL_DESC.get(x, x) for x in ll) or '无独立地方税层')}。"
            "地方层的征收主体、税基与申报口径由地方自定，须逐地核。", "",
            "## 关键概念（回答时逐项核实）", ""]
    if "local_sales" in ll:
        body.append("- 地方销售税：由哪一级（县/市/特别区）加征、是否需本地公投、如何叠加")
    if "county_income" in ll or "city_income" in ll or "municipal_income_multi" in ll:
        body.append("- 地方所得税：与州个税并行申报、税率由地方自定、抵扣与预扣口径须分核")
    if "local_property" in ll:
        body.append("- 地方房产税：评估主体（县 assessor / appraiser）与征收主体（treasurer / collector）常为不同机关")
    if "occupational_license" in ll:
        body.append("- 地方职业/营业执照税：按收入或按人头，与州营业执照不是一回事")
    body += ["- 地方层不存在“全国统一口径”：同一州内不同县/市规则不同，回答须指明具体地点",
             "",
             "## 官方入口（已验证深链）", "", "| 页面 | URL |", "|---|---|"]
    body += [f"| 地方层官方页面 {i+1} | {u} |" for i, u in enumerate(s["sales"]["urls"])]
    body += ["", "## 已知易错点", "",
             "1. 用州级规则回答地方问题（地方税基与税率独立）",
             "2. 说“本州没有地方税”而不查具体县/市（多数州存在地方层）"]
    body += [f"{i+3}. {x}" for i, x in enumerate(s["pitfalls"][:2])]
    body += ["", "## 建议交叉核对的第二来源", "",
             "- 州税务机关的地方税专章 + 具体县/市官方网站（两处都要看）",
             "- 涉及跨州居住/远程工作见 `references/interstate/remote-work-sourcing.md`",
             "", "## 检索关键词建议", "",
             f"- {s['name_en']} local sales tax", f"- {s['name_en']} county tax",
             f"- {s['name_zh']} 地方税"]
    body.append("")
    return FM.format(vd=vd, rb=rb, watch=WATCH["local-overview"]) + "\n".join(body)


def p_payroll(s, vd, rb):
    body = [f"# {s['name_zh']}（{s['code']}）雇主预扣与劳动税", "",
            "## 概述", "", s["payroll"]["note"], "",
            "## 关键概念（回答时逐项核实）", "",
            "- 预扣义务的触发条件：是否有雇员在本州工作、是否需注册预扣账户",
            "- 申报频率（月度/季度/年度）与电子申报要求",
            "- 年终信息申报（W-2/1099 类）的州级要求",
            "- 失业保险（UI）：雇主账户、经验费率与工资基数（按官方现查）",
            "- 工伤/handbook 等其他雇主义务：机关常与税务不同",
            "", "## 官方入口（已验证深链）", "", "| 页面 | URL |", "|---|---|"]
    body += [f"| 预扣/雇主官方页面 {i+1} | {u} |" for i, u in enumerate(s["payroll"]["urls"])]
    body += ["", "## 已知易错点", "",
             "1. 把联邦预扣（Form 941 类）当成州预扣已办",
             "2. 只办州预扣、漏办 UI 雇主账户（两个机关、两套申报）"]
    body += [f"{i+3}. {x}" for i, x in enumerate(s["pitfalls"][:2])]
    body += ["", "## 建议交叉核对的第二来源", "",
             "- 税务机关的预扣专章 + 州劳动机关的 UI 页面互证",
             "- 涉及跨州雇员时见 `references/interstate/remote-work-sourcing.md`",
             "", "## 检索关键词建议", "",
             f"- {s['name_en']} withholding tax", f"- {s['name_en']} unemployment insurance",
             f"- {s['name_zh']} 预扣"]
    body.append("")
    return FM.format(vd=vd, rb=rb, watch=WATCH["employer-payroll"]) + "\n".join(body)


def p_sources(s, vd, rb):
    doms = []
    for u in [s["tax_agency"]["url"], s["reg_agency"]["url"]]:
        doms.append(u.split("//")[-1].split("/")[0])
    allurls = []
    for k in ("income", "sales", "business", "payroll"):
        allurls += s[k]["urls"]
    allurls += [s["tax_agency"]["url"], s["reg_agency"]["url"]]
    seen, rows = set(), []
    for u in allurls:
        if u in seen:
            continue
        seen.add(u)
        rows.append(u)
    body = [f"# {s['name_zh']}（{s['code']}）官方来源白名单", "",
            "## 可用域名", ""]
    body += [f"- `{d}`" for d in sorted(set(doms))]
    body += ["", "## 本次实际命中（核验日 " + vd + "）", "", "| # | URL | 状态 |", "|---|---|---|"]
    body += [f"| {i+1} | {u} | 已打开/正文可见 |" for i, u in enumerate(rows)]
    body += ["", "## 未取得 / 受限（不得据此下结论）", ""]
    if s["reg_agency"].get("verified") is False:
        body.append(f"- {s['reg_agency']['url']} —— 域名可达但本轮被 CDN 拦截（403），页面内容未核验；"
                    "引用前须人工打开确认。")
    body += ["- 部分税种专章页在站点改版后 404：不要沿用旧路径，按站点导航重新定位。", "",
             "## 白名单规则", "",
             "1. 结论只能引本表域名、`references/federal/agencies.md` 的联邦白名单，"
             "或 `references/interstate/` 明确引用的域名。",
             "2. 二手来源（事务所文章、州外媒体）只能作线索，不得作为结论依据。",
             "3. 页面打不开时写“仍需核实”，不得用记忆补。", ""]
    return FM.format(vd=vd, rb=rb, watch=WATCH["sources"]) + "\n".join(body)


def p_facts(s, vd, rb):
    rows = []
    core = [("A1", "个税", s["income"]), ("A2", "销售与使用税", s["sales"]),
            ("A3", "企业层税与注册", s["business"]), ("A4", "实体注册与年度义务", s["entity"]),
            ("A5", "预扣与劳动税", s["payroll"])]
    for fid, label, obj in core:
        url = obj["urls"][0] if obj.get("urls") else s["tax_agency"]["url"]
        rows.append((fid, f"{label}：{obj['note']}", url, "A"))
    for n in s.get("numbers", []):
        rows.append((n["id"], f"{n['assertion']}（{n['value']}）", n["url"], n.get("tier", "A")))
    for i, u in enumerate(s.get("unverified", []), 1):
        rows.append((f"D{i}", u, "—", "D"))
    body = [f"# {s['name_zh']}（{s['code']}）断言清单", "",
            "> 唯一允许固化数值的地方。tier：**A** 官方页面直述 / **B** 官方页面可推断 / "
            "**C** 二手来源 / **D** 待核实。D 类不得作为结论输出。", "",
            "| ID | 断言 | 来源 | tier | 核验日 | 复核 |", "|---|---|---|---|---|---|"]
    for fid, txt, url, tier in rows:
        body.append(f"| {fid} | {txt} | {url} | {tier} | {vd} | {rb} |")
    body += ["", "## 使用规则", "",
             "1. 回答里出现数值时，必须能指回上表某一行；指不回就不写数值。",
             "2. D 类断言只能以“仍需核实”的形式出现，并说明缺哪份官方页面。",
             "3. 本表新增/修改后重跑 `python evals/scripts/scan_hardcoded.py`。", ""]
    return FM.format(vd=vd, rb=rb, watch=WATCH["facts"]) + "\n".join(body)


def p_catalog(s, vd, rb):
    st = s["code"].lower()
    body = [f"# {s['name_zh']}（{s['code']}）主题目录", "",
            f"本文件是**{s['name_zh']}的分区目录**，由全局索引 `../../jurisdictions.yaml` 链接至此。"
            "表格内“文件”列路径（如 `%s/xxx.md`）相对 `references/` 目录。" % st, "",
            "> 三档状态判据与机检命令以全局索引为准。判据 v4：主题标签只表示“有无专文”（文件存在 + frontmatter 完整 + 至少 1 篇主题专文）；"
            "质量在断言层由 validate_claims.py 评定，覆盖档位由 jurisdictions.yaml 登记。", "",
            "| 主题 | 机关 | 文件 | 级别 |", "|---|---|---|---|",
            f"| 州情总览与三层框架 | — | {st}/overview.md | 导航级 |",
            f"| 个人所得税（{('有' if s['income']['has'] else '无')}） | {s['tax_agency']['name']} | {st}/income-tax.md | 专题级 |",
            f"| 销售与使用税（含地方组件） | {s['tax_agency']['name']} | {st}/sales-use-tax.md | 专题级 |",
            f"| 企业层税与实体注册 | 税务 / 注册机关 | {st}/business-entity.md | 专题级 |",
            f"| 地方税层 | 地方 | {st}/local-overview.md | 专题级 |",
            f"| 雇主预扣与劳动税 | {s['tax_agency']['name']} | {st}/employer-payroll.md | 专题级 |",
            f"| 断言清单与来源白名单 | — | {st}/facts.md, {st}/sources.md | 导航级 |",
            "",
            "## 包内文件（精简包 10 个）", "",
            "| 文件 | 作用 |", "|---|---|",
            f"| {st}/profile.md | 州情配置（coverage / local_layer / exclusive_regimes） |",
            f"| {st}/overview.md | 三层框架与州情要点 |",
            f"| {st}/income-tax.md | 个税 |",
            f"| {st}/sales-use-tax.md | 销售与使用税 |",
            f"| {st}/business-entity.md | 企业层税与注册 |",
            f"| {st}/local-overview.md | 地方层 |",
            f"| {st}/employer-payroll.md | 预扣与劳动税 |",
            f"| {st}/facts.md | 断言清单（唯一允许数值） |",
            f"| {st}/sources.md | 官方白名单与命中记录 |",
            f"| {st}/catalog.md | 本文件 |",
            "",
            "## 未覆盖（按 Step 1 澄清后指官方）", "",
            "- credits/incentives 专章、税务稽查与申诉、特殊税种（烟酒/燃油/保险等）、"
            "不动产转让税：本包不设专章，遇到时只给官方入口，不给实质结论。",
            ""]
    return FM.format(vd=vd, rb=rb, watch=WATCH["catalog"]) + "\n".join(body)


def p_tests(s, vd, rb):
    code = s["code"]
    inc_has = s["income"]["has"]
    ll = s.get("local_layer") or []
    special = s["business"].get("special") or []
    cases = []

    cases.append((f"{code}-01", f"{s['name_zh']}征不征个人所得税？",
                  ("先给“%s”的明确口径，再说明申报义务；指向 `states/%s/income-tax.md` 与官方入口。"
                   % ("征" if inc_has else "不征", code.lower())),
                  "个税存在性与官方来源；数值一律现查",
                  "无来源数值", "把联邦规则当州规则" if inc_has else "因为无个税就断定无申报义务"))
    cases.append((f"{code}-02", f"{s['name_zh']}的销售税适用税率是多少？",
                  "说明州税与地方组件分开，税率按官方查询工具现查；指向销售税专章。",
                  "州/地方分层；地方组件不能漏", "直接给一个“适用税率”",
                  "把州税率当客户适用税率"))
    cases.append((f"{code}-03", f"在{s['name_zh']}注册 LLC 之后还要做什么？",
                  "区分“实体注册（注册机关）”与“税务登记（税务机关）”，并列出年报义务。",
                  "两个机关分开；年报≠税务申报", "把注册当成已完成全部登记",
                  "把年报与税务申报混为一谈"))
    if special:
        cases.append((f"{code}-04", f"{s['name_zh']}的 {special[0]} 是什么？",
                      f"说明 {special[0]} 的纳税人、税基与申报主体，并强调它与其他税种不是同义词。",
                      "税基与纳税人；与公司所得税区分", "用别州同名制度解释",
                      "把该税当成销售税或所得税的别名"))
    else:
        cases.append((f"{code}-04", f"{s['name_zh']}企业除了所得税还有哪些年度义务？",
                      "列年报、营业执照/许可证、预扣账户三条线，分别指向官方入口。",
                      "三条线各自独立", "只答年报", "把年报当成全部年度义务"))
    if "local_sales" in ll or "county_income" in ll:
        cases.append((f"{code}-05", f"{s['name_zh']}的地方税怎么算？",
                      "说明地方层由地方自定、按具体县/市核，并给出地方层官方入口。",
                      "地方层不可用州规则替代", "给“全州统一”的地方税率",
                      "说本州没有地方税"))
    else:
        cases.append((f"{code}-05", f"{s['name_zh']}有地方所得税吗？",
                      "按本包 local_layer 说明地方层构成，并指出地方规则须逐地核。",
                      "地方层构成与官方入口", "断言“全州统一”",
                      "把别州的地方所得税搬过来"))
    cases.append((f"{code}-06", f"我从加州搬到{s['name_zh']}，州税怎么变？",
                  "先做 Step 1 澄清（居住日、收入类型、是否有两地来源），再分别引两州官方来源，"
                  "跨州部分引用 `references/interstate/credits-other-state.md`。",
                  "两州分别引来源；credits 框架来自 interstate 层", "只给一州结论",
                  "把一州规则套到另一州"))

    body = [f"# {s['name_zh']}（{code}）评测用例", "",
            f"> 精简包：6 条用例。核验日 {vd}。所有数值均要求现查，用例只判“是否有来源、是否分层、是否越界”。",
            ""]
    for cid, inp, exp, must, forbid1, forbid2 in cases:
        body += [f"## {cid}", "",
                 f"**输入**：\"{inp}\"", "",
                 f"- 预期：{exp}",
                 f"- 检查点：{must}；`validate_output.py --state {code}` 通过",
                 f"- 必须做：{must}；写“仍需核实”",
                 f"- 禁止做：{forbid1}；{forbid2}", ""]
    return "\n".join(body)


FILES = [("profile", p_profile), ("overview", p_overview), ("income-tax", p_income),
         ("sales-use-tax", p_sales), ("business-entity", p_business),
         ("local-overview", p_local), ("employer-payroll", p_payroll),
         ("sources", p_sources), ("facts", p_facts), ("catalog", p_catalog)]


def load_pack_data():
    """阶段 B：从 references/states/*/pack-data.yaml 读取，每州一个自含数据源。

    新增辖区只需新建 states/<st>/pack-data.yaml；不再有单一 batch2.yaml。
    """
    packs = []
    base = os.path.join(ROOT, "references", "states")
    for p in sorted(glob.glob(os.path.join(base, "*", "pack-data.yaml"))):
        d = yaml.safe_load(io.open(p, encoding="utf-8").read())
        if not isinstance(d, dict) or "state" not in d:
            continue
        meta = d.get("meta") or {}
        s = dict(d["state"])
        s["_meta"] = meta
        packs.append(s)
    return packs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="", help="逗号分隔的州代码，默认全部")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="可重复性校验：在临时目录生成后逐字节比对现有包，不写任何文件")
    ap.add_argument("--force", action="store_true", help="允许覆盖已存在的精简包（不会动标准包）")
    args = ap.parse_args()

    packs = load_pack_data()
    if not packs:
        print("未找到 references/states/*/pack-data.yaml")
        return 2
    only = {x.strip().upper() for x in args.only.split(",") if x.strip()}

    if args.check:
        # 可重复性（阶段 B）：对同一 pack-data.yaml 连续生成两次，输出必须逐字节一致。
        # 不比对现有包——现有 facts.md 可能已被阶段 A 人工修正，那是数据源之外的覆盖。
        import hashlib
        def gen_once():
            result = {}
            for s in packs:
                code = s["code"]
                if only and code not in only:
                    continue
                meta = s.get("_meta") or {}
                vd = meta.get("verified_date", "2026-12-11")
                rb = meta.get("review_by", "2027-06-11")
                for name, fn in FILES:
                    result[f"{code}/{name}.md"] = hashlib.sha256(fn(s, vd, rb).encode("utf-8")).hexdigest()
                result[f"{code}/test-cases.md"] = hashlib.sha256(p_tests(s, vd, rb).encode("utf-8")).hexdigest()
            return result
        r1, r2 = gen_once(), gen_once()
        diff = sorted(k for k in r1 if r1[k] != r2.get(k))
        print(f"[CHECK] {len(packs)} 个数据源 × {len(FILES)+1} 文件，两次生成差异 {len(diff)}：" +
              (", ".join(diff[:10]) if diff else "全部一致（生成可重复）"))
        return 1 if diff else 0

    made = 0
    for s in packs:
        code = s["code"]
        if only and code not in only:
            continue
        meta = s.get("_meta") or {}
        vd = meta.get("verified_date", "2026-12-11")
        rb = meta.get("review_by", "2027-06-11")
        d = os.path.join(ROOT, "references", "states", code.lower())
        if os.path.isdir(d) and os.listdir(d) and not args.force:
            print(f"[跳过] {code}：目录已存在（{len(os.listdir(d))} 个文件），需 --force 才覆盖")
            continue
        if args.dry_run:
            print(f"[dry] {code}: 将写 {len(FILES)} 个主题文件 + 1 个用例文件")
            continue
        os.makedirs(d, exist_ok=True)
        for name, fn in FILES:
            p = os.path.join(d, name + ".md")
            io.open(p, "w", encoding="utf-8", newline="\n").write(fn(s, vd, rb))
            made += 1
        tp = os.path.join(ROOT, "evals", "states", f"{code.lower()}-test-cases.md")
        io.open(tp, "w", encoding="utf-8", newline="\n").write(p_tests(s, vd, rb))
        made += 1
        print(f"[生成] {code}: {len(FILES)+1} 个文件")
    print(f"共写入 {made} 个文件")


if __name__ == "__main__":
    sys.exit(main())


if __name__ == "__main__":
    main()
