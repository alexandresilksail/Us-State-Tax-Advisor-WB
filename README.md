# US State Tax Advisor (WorkBuddy)

A research-agent Skill for US state & local tax/compliance questions. It does **not** store tax-rate answers in a knowledge base; instead it enforces an intake → research → cross-verification → seven-section answer workflow, using only official government sources with access dates and confidence tiers.

## Coverage

9 jurisdictions with full verified packs: **NY, CA, TX, FL, WA, IL, MA, NJ, PA**.
All other states + DC: no template applied — the skill points to official authorities and uses the generic workflow.

## Structure

```
SKILL.md                       # entry point: scope gate, 4-step workflow, isolation rules
agents/openai.yaml             # agent default prompt
references/
  topic-catalog.md             # global index across all jurisdiction catalogs
  state-pack-template.md       # skeleton for adding a jurisdiction
  style-guide.md               # answer style / humor rules
  verification-protocol.md     # A/B/C/D source tiers, cross-verification
  catalogs/<state>.md          # per-jurisdiction topic partition
  <state>/                     # 19 files: profile, sources, inventory-log,
                               # 16 base topics, local-overview
evals/
  validate_catalog.py          # checks every catalog partition
  validate_output.py           # checks a real answer; --state <code> isolation
  <state>-test-cases.md        # behavioral (blind) test cases
```

## Install

Place the folder at `~/.workbuddy/skills/us-state-tax-advisor` (or use it as the bundled skill of the "帆影合规官 / Sail Compliance Officer" expert package), then invoke:

```
@skill:us-state-tax-advisor <your question>
```

## Validation

```bash
python evals/validate_catalog.py
python evals/validate_output.py --self-test
python evals/validate_output.py answer.md --state NY
```

## Key rules

- No tax rate / threshold / deadline / form number from memory — official sources only.
- A/B/C/D source tiers; every figure carries a URL + access date + confidence.
- Strict state isolation: a NY answer never imports another state's terms and vice versa.
- Jurisdiction guard: federal-only questions are answerable with a tier label; multi-state questions are split; uncovered jurisdictions are not templated.
