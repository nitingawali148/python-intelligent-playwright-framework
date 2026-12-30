# prompts/CLAUDE.md

Guidance for versioned AI prompt specifications in `prompts/` and code templates in `prompts/templates/`.

## Files

- `v1_test_generation.md` — User story & acceptance criteria -> positive/negative/boundary UI & API scenarios (no code output)
- `v2_api_validation.md` — Endpoint + payload + expected status -> API & JSON schema validation instructions
- `v3_failure_analysis.md` — Failure message, screenshot, logs -> root-cause classification (`Application defect`, `Automation defect`, `Locator issue`, `Test data issue`, `Environment issue`, `Infrastructure issue`)
- `v4_self_healing.md` — Failed locator, page HTML, error -> proposed alternative locator (engineer approval required)
- `templates/ui_test_template.md` — Arrange-Act-Assert UI test snippet template
- `templates/api_test_template.md` — Arrange-Act-Assert API test snippet template

## Conventions

- Maintain prompts as standalone versioned Markdown files (`v<N>_<name>.md`) rather than hard-coding prompt text in `agents/`.
- Every versioned prompt must include these six sections:
  1. `## Objective`
  2. `## Required Inputs`
  3. `## Instructions`
  4. `## Expected Output`
  5. `## Constraints`
  6. `## Validation Criteria`
- Keep safety constraints intact: no hard-coded secrets (`v2`), no automatic code changes (`v3`), and mandatory human approval before applying healed locators (`v4`).
