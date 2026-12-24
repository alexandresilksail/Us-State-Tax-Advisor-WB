# -*- coding: utf-8 -*-
"""生成空白名片骨架：不预置任何事实、机关名、域名或日期。

用法：python tools/new_card.py NY [NY.yaml 输出路径]
"""
import os
import sys

TEMPLATE = """schema_version: 1
code: {code}
name_en:
name_zh:
official_domains: []
agencies:
  tax:      {{name: , url: , anchor: , checked: }}
  entity:   {{name: , url: , anchor: , checked: }}
  labor_ui: {{name: , url: , anchor: , checked: }}
extra_agencies: []
facts:
  income_tax:           {{value: , url: , anchor: , checked: , negative: , reviewed: }}
  sales_tax:            {{value: , url: , anchor: , checked: , negative: , reviewed: }}
  business_taxes_index: {{url: , anchor: , checked: }}
  local_layer:          {{value: , url: , anchor: , checked: , negative: , reviewed: }}
  convenience_rule:     {{value: , url: , anchor: , checked: , negative: , reviewed: }}
  sst:                  {{value: , url: , anchor: , checked: , negative: , reviewed: }}
topics:
  property_tax:  {{url: , anchor: , checked: }}
  estate_tax:    {{url: , anchor: , checked: }}
  transfer_tax:  {{url: , anchor: , checked: }}
  special_taxes: {{url: , anchor: , checked: }}
  licenses:      {{url: , anchor: , checked: }}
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
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(TEMPLATE.format(code=code))
    print("created", out)


if __name__ == "__main__":
    main()
