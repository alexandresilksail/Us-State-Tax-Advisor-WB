# -*- coding: utf-8 -*-
"""生成空白名片骨架（schema 1）：不预置任何事实、机关名、域名或日期。

用法：python tools/new_card.py NY [输出路径]
"""
import os
import sys

TEMPLATE = """schema_version: 1
code: "{code}"
name_en: ""
name_zh: ""
official_domains: []
agencies:
  tax:
    name: ""
    url: ""
    anchor: ""
    checked: ""
  entity:
    name: ""
    url: ""
    anchor: ""
    checked: ""
  labor_ui:
    name: ""
    url: ""
    anchor: ""
    checked: ""
topics: {{}}
extensions: {{}}
deep: null
"""


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: new_card.py <ST> [output.yaml]")
    code = sys.argv[1].upper()
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        "us-state-tax-advisor", "references", "states", code + ".yaml")
    if os.path.exists(out):
        sys.exit(f"已存在，不覆盖：{out}")
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(TEMPLATE.format(code=code))
    print("created", out)
if __name__ == "__main__":
    main()
