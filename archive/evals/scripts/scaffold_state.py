#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成新辖区州包骨架（**只建骨架，不写任何规则内容**）。

设计约束（刻意为之）：
  - 默认输出到 `./scaffold-out/<code>/`，**不碰**真实 skill 目录；
    确需直接落到 skill 内时必须显式 `--allow-in-skill`。
  - 不生成任何税率、门槛、期限、表格号、机关名——全部是 `<待填>` 占位。
  - 不自动改 `references/jurisdictions.yaml`：注册表必须人工登记（唯一事实来源）。
  - `coverage` 一律写 `none`，等内容建完再人工升级，禁止脚本虚标。

用法：
  python evals/scripts/scaffold_state.py --code XX --name-en "State Name" --name-zh "中文名"
  python evals/scripts/scaffold_state.py --code XX --name-en "..." --name-zh "..." \\
      --out /tmp/pack --force
  python evals/scripts/scaffold_state.py --self-test      # 在临时目录自测，产出即清理

退出码：0 成功；1 拒绝执行或失败。
"""
import argparse
import datetime as dt
import os
import shutil
import sys
import tempfile

try:
    import yaml
except ImportError:
    yaml = None

TOPICS = [
    ("overview", "税制与机关总览"),
    ("income-tax", "个人所得税（含居民认定）"),
    ("business-tax", "公司税 / 实体层税 / pass-through"),
    ("sales-use-tax", "销售与使用税"),
    ("employer-payroll", "雇主预扣与工资税"),
    ("property-tax", "房产税"),
    ("estate-tax", "遗产与继承税"),
    ("real-estate-transfer", "不动产转让税"),
    ("special-taxes", "专项税（烟酒燃油等）"),
    ("entity-registration", "实体设立与持续备案"),
    ("licenses-permits", "执照与许可"),
    ("tax-administration", "税务管理与争议"),
    ("credits-incentives", "税收抵免与激励"),
    ("other-compliance", "其他合规义务"),
    ("verification-notes", "待核实项与官方口径冲突"),
]

FM_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "<待填：本文件哪些内容会随税年/立法变化>"
---

"""

BODY_TMPL = """# {code} {title} — {zh}

> 骨架文件。**除结构外全部为占位**：不得凭记忆填写任何税率、门槛、期限、金额、表格号。
> 填法见 `references/shared/state-pack-template.md`；本辖区 `facts.md` 是唯一允许固化数值的地方。

## 概述
`<待填：一句话说明该主题在本辖区的适用边界>`

## 负责机关
`<待填：官方英文机关名 + 官方域名/入口 URL + 访问日期>`

## 关键概念（回答时逐项核实）
- `<待填>`

## 官方入口（经实际打开验证的深链，≥2）
| 页面 | URL | 访问日 |
|---|---|---|
| `<待填>` | `<待填>` | `<待填>` |

## 已知易错点（Known pitfalls）
1. `<待填>`

## 建议交叉核对的第二来源（Recommended second source）
- `<待填>`

## 检索关键词建议
- `<待填>`
"""

FACTS_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "<待填：本表断言在哪些规则变动后需重核>"
---

# {code} Facts — 断言清单（结论与数值的唯一固化处）

> tier 映射：**A→高、B→中、C→低（须标"待核实"）、D→不可用（禁止引用）**。
> 无官方来源的断言一律删除或降入 D 节。本表数值仅供内部对照，回答仍须按税年现查并记录访问日期。

## A. 结构性断言（不随税年变化）

| # | 断言 | 来源 | tier | 核验 | 复核 |
|---|---|---|---|---|---|
| A1 | `<待填>` | `<待填 URL>` | `<A/B/C>` | {today} | {review_by} |

## B. 数值型断言

### B1 已实查（存档对照；回答仍须现查）

| # | 断言 | 来源 | tier | 核验 | 复核 |
|---|---|---|---|---|---|
| B1-1 | `<待填>` | `<待填 URL>` | `<A/B>` | {today} | {review_by} |

### B2 不固化（须现查，禁止凭记忆）

- `<待填：税种 → 该税种的哪个官方页负责公布数值>`

## C. 官方口径冲突 / 待核实

| # | 断言 | 冲突详情 | 来源 | tier | 处理 |
|---|---|---|---|---|---|
| C1 | `<待填>` | `<待填>` | `<待填 URL>` | C | `<待填>` |

## D. 待核实（无官方确认前不得作为结论）

| # | 断言 | 缺什么 | 处理 |
|---|---|---|---|
| D1 | `<待填>` | `<待填>` | `<待填>` |
"""

CATALOG_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "<待填>"
---

# {code} Topic Catalog — {zh}主题分区（索引，非规则本身）

> 表格「文件」列路径相对 `references/states/`。状态只允许 `专题级` / `导航级` / `未覆盖`。
> 判据与机检命令见 `evals/scripts/validate_catalog.py`；过不了机检就写 `导航级`，不要硬凑。

## A. 税务

| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| `<待填>` | `<待填>` | {low}/overview.md | 导航级 |

## B. 实体与许可

| 主题 | 主管机关 | 文件 | 状态 |
|---|---|---|---|
| `<待填>` | `<待填>` | {low}/entity-registration.md | 导航级 |
"""

SOURCES_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "官方域名是否变更、入口页是否迁移、深链是否 404"
---

# {code} Sources — {zh}官方来源白名单

> 来源分级见 `../../shared/source-policy.md`。只有本白名单域名与联邦白名单（见 `../../federal/agencies.md`）可作关键结论来源。
> 访问日期：{today}。实际命中证据见 `inventory-log.md`。**失败页与未验证的推测 URL 严禁作来源。**

## 州级机关

| 机关 | 域名 | 用途与主入口 | 状态 |
|---|---|---|---|
| `<待填>` | `<待填>` | `<待填>` | `<待验证/已打开>` |

## 本次实际命中的关键深链（二级页面，非首页）

| 页面 | URL | 机关 | 用途 |
|---|---|---|---|
| `<待填>` | `<待填>` | `<待填>` | `<待填>` |

## 全球化注意事项

- 税率、门槛、截止日、表格号**一律不写入主题文件**，回答时按税年现查并交叉验证。
"""

INVENTORY_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "已实际打开检查的页面清单与其访问日期，失败页需重试"
---

# {code} Inventory Log — {zh}实际访问记录

> 只记录实际打开/命中的官方页面，**只追加，不改写历史**。失败页与推测 URL 严禁作来源。访问日期：{today}。

## 成功命中

| 页面 | URL | 机关 | 结果 |
|---|---|---|---|
| `<待填>` | `<待填>` | `<待填>` | `<待填>` |

## 失败 / 未验证 / 注意

| URL | 问题 | 处理 |
|---|---|---|
| `<待填>` | `<待填>` | `<待填>` |

## 跨州污染检查

- 本包内其他辖区官方域名：`<待填：应为 0 处>`
- 其他辖区专属制度名出现位置：`<待填：应仅在"禁止/无"语境>`
"""

PROFILE_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "州级税种结构、居民/非居民认定、地方层是否存在（与 jurisdictions.yaml 的 local_layer 对齐）"
---

# {code} Profile — {zh}州情配置

> 由 `../../shared/state-pack-template.md` 第 1 节规范定义，供机检脚本读取。取值必须来自官方来源，未臆造。

```yaml
state: {code}
state_name: {name_en}
coverage: none
pack_path: states/{low}
local_layer: {ll_repr}   # 三态：unknown / none / 列表（来自注册表，未核实不要写 []）
exclusive_regimes: []    # <待填：仅官方确认的专属制度名>
file_variants:
  local_layer: local-overview.md
```

## 说明
- `coverage` 起始为 `none`：内容与 `facts.md` 建完、三个脚本全绿后再人工升级为 `basic` / `full`。
- `<待填：地方层结构说明；无地方层则明确写"无">`
- `<待填：州级核心税种结构（只写机制，不写数值）>`
- `<待填：关键机关>`
- 隔离性由 `evals/scripts/validate_output.py --state {code}` 以正向来源溯源检查。
"""

LOCAL_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "<待填>"
---

# {code} Local Overview — {zh}地方层总览

> 骨架文件。`local_layer` 为空则本节只说明"无显著地方层"，不建具体地方税种描述。

## 概述
`<待填：地方层有哪些层级（市/县/学区/特别区），各征什么>`

## 负责机关
`<待填>`

## 关键概念
- `<待填>`

## 官方入口
| 页面 | URL |
|---|---|
| `<待填>` | `<待填>` |

## 已知易错点
1. `<待填>`
"""


def write(path, text, force):
    if os.path.exists(path) and not force:
        raise SystemExit(f"拒绝覆盖已存在文件：{path}（需要 --force）")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


SPECIAL_TMPL = """---
last_verified: {today}
review_by: {review_by}
watch: "<待填：本专项税在哪些立法/税年变动后需重核>"
---

# {code} Special Tax — <待填：专项税名，如 special-motor-fuel.md>

> **扩展槽文件**：本辖区特有的专项税（烟酒 / 燃油 / 保险 / 博彩 / 码头等）一个税一个文件，
> 文件名用 `special-<name>.md`。默认不建具体税种，等核实官方来源后再重命名并填内容。
> 不得把别州的专项税搬来填数；数值只进 `facts.md`。

## 概述
`<待填：该专项税的纳税人 / 税基 / 征收机关>`

## 负责机关
`<待填：官方英文机关名 + 官方域名 + 访问日期>`

## 关键概念（回答时逐项核实）
- `<待填>`

## 官方入口（经实际打开验证的深链，≥2）
| 页面 | URL | 访问日 |
|---|---|---|
| `<待填>` | `<待填>` | `<待填>` |

## 已知易错点
1. `<待填>`

## 建议交叉核对的第二来源
- `<待填>`
"""


def scaffold(code, name_en, name_zh, out, force, today, local_layer=None):
    code = code.upper()
    low = code.lower()
    review_by = f"{int(today[:4]) + 1}{today[4:]}"
    root = os.path.join(out, low)
    local_layer = local_layer or []

    ll_repr = repr(local_layer) if isinstance(local_layer, str) else (
              "[" + ", ".join(str(x) for x in local_layer) + "]" if local_layer else "unknown")
    write(os.path.join(root, "profile.md"),
          PROFILE_TMPL.format(code=code, name_en=name_en, name_zh=name_zh, zh=name_zh,
                              low=low, today=today, review_by=review_by, ll_repr=ll_repr), force)
    write(os.path.join(root, "facts.md"),
          FACTS_TMPL.format(code=code, today=today, review_by=review_by), force)
    write(os.path.join(root, "catalog.md"),
          CATALOG_TMPL.format(code=code, zh=name_zh, low=low, today=today, review_by=review_by), force)
    write(os.path.join(root, "sources.md"),
          SOURCES_TMPL.format(code=code, zh=name_zh, today=today, review_by=review_by), force)
    write(os.path.join(root, "inventory-log.md"),
          INVENTORY_TMPL.format(code=code, zh=name_zh, today=today, review_by=review_by), force)
    write(os.path.join(root, "local-overview.md"),
          LOCAL_TMPL.format(code=code, zh=name_zh, today=today, review_by=review_by), force)
    for slug, zh in TOPICS:
        write(os.path.join(root, f"{slug}.md"),
              FM_TMPL.format(today=today, review_by=review_by)
              + BODY_TMPL.format(code=code, title=slug, zh=zh), force)
    # special-<name>.md 扩展槽：一个占位文件，说明命名与填法（核实后按需复制成多个专项税文件）
    write(os.path.join(root, "special-template.md"),
          SPECIAL_TMPL.format(code=code, today=today, review_by=review_by), force)
    n = len(TOPICS) + 7
    print(f"已生成骨架 {n} 个文件 → {root}")
    print("提醒：骨架不含任何规则内容；下一步 → 人工登记 jurisdictions.yaml（coverage: none）→ 填内容 → 建 facts 断言 → 跑三个脚本 → 定档")
    return 0


def self_test():
    tmp = tempfile.mkdtemp(prefix="scaffold-selftest-")
    try:
        today = dt.date.today().isoformat()
        scaffold("ZZ", "Test State", "测试州", tmp, False, today)
        d = os.path.join(tmp, "zz")
        files = sorted(os.listdir(d))
        need = {"profile.md", "facts.md", "catalog.md", "sources.md",
                "inventory-log.md", "local-overview.md"}
        missing = need - set(files)
        assert not missing, f"缺文件：{missing}"
        for fn in files:
            t = open(os.path.join(d, fn), encoding="utf-8").read()
            assert t.startswith("---\n"), f"{fn} 缺 frontmatter"
            for k in ("last_verified", "review_by", "watch"):
                assert f"{k}:" in t, f"{fn} 缺 {k}"
            assert "coverage: none" not in t or fn == "profile.md"
        # 幂等保护：无 --force 时不得覆盖
        try:
            scaffold("ZZ", "Test State", "测试州", tmp, False, today)
        except SystemExit:
            pass
        else:
            raise AssertionError("未加 --force 却覆盖了已有文件")
        print(f"SELF-TEST OK  ({len(files)} 个文件，均含 frontmatter)")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--code")
    ap.add_argument("--name-en")
    ap.add_argument("--name-zh")
    ap.add_argument("--from-registry", metavar="CODE",
                    help="从 references/jurisdictions.yaml 读取该辖区的 code/name/local_layer，免手填参数")
    ap.add_argument("--out", default=os.path.join(os.getcwd(), "scaffold-out"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--allow-in-skill", action="store_true",
                    help="允许直接把骨架写进 skill 的 references/states/ 下（默认禁止，防止误建州目录）")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    if args.self_test:
        return self_test()

    # --from-registry：从注册表取名称与 local_layer（阶段 B）
    from_code = args.from_registry.upper() if args.from_registry else None
    local_layer = None
    if from_code:
        if yaml is None:
            print("需要 pyyaml 才能使用 --from-registry：python -m pip install pyyaml")
            return 1
        skill_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        reg = os.path.join(skill_root, "references", "jurisdictions.yaml")
        data = yaml.safe_load(open(reg, encoding="utf-8"))
        j = next((x for x in (data.get("jurisdictions") or [])
                  if str(x.get("code", "")).upper() == from_code), None)
        if not j:
            print(f"注册表中无辖区 {from_code}；请先在 jurisdictions.yaml 登记。")
            return 1
        args.code = from_code
        args.name_en = j.get("name_en")
        args.name_zh = j.get("name_zh")
        local_layer = j.get("local_layer")

    if not (args.code and args.name_en and args.name_zh):
        ap.print_help()
        return 1

    skill_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = os.path.abspath(args.out)
    in_skill = out.rstrip("\\/").replace("\\", "/").startswith(
        skill_root.replace("\\", "/") + "/references/states")
    if in_skill and not args.allow_in_skill:
        print("拒绝：目标在 skill 的 references/states/ 内。默认只允许输出到独立目录。\n"
              "      确需直接落盘请加 --allow-in-skill，并确认已先在 jurisdictions.yaml 登记。")
        return 1
    if in_skill:
        target = os.path.join(out, args.code.lower())
        if os.path.exists(target):
            print(f"拒绝：{target} 已存在。新增辖区目录须人工确认。")
            return 1

    return scaffold(args.code, args.name_en, args.name_zh, out, args.force,
                    dt.date.today().isoformat(), local_layer=local_layer)


if __name__ == "__main__":
    sys.exit(main())
