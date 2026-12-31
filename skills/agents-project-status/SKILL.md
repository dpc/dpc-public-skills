---
name: agents-project-status
description: AGENTS.project-status.md file convention/format description
---

# Project status

`./AGENTS.project-status.md` records project status as a Markdown list of key-value pairs:

```markdown
- kind: infra, code
- audience: personal
- maturity: experiment
- compatibility: none
- criticality: high
```

Write one `- key: value` item per line. When reading existing files, also
accept `key: value` lines without bullets. Keys use lowercase kebab-case.
Comma-separated lists run from most to least important. Fields are independent
and optional. Missing values are unknown. Projects can add keys and values.

- `kind`: What the project contains: `infra` (declarative infrastructure),
  `code`, `prompts` (including skills), `docs`, `data`, `research`, `assets`.
- `audience`: Intended users:
  `personal` (the author), `internal` (a known group), `public` (anyone).
  Source visibility is separate.
- `maturity`: Current stage: `experiment` (exploring an idea), `development`
  (building for lasting use), `production` (in active use), `maintenance`
  (primarily upkeep), `archived` (historical). Start new projects with
  `maturity: experiment`.
- `compatibility`: `none` (no guarantees), `best-effort` (compatibility where
  practical), `strict` (established guarantees hold).
- `criticality`: Cost of failure:
  `low` (cheap to recover), `normal` (disruptive), `high` (serious harm or irreversible loss).

If you create this file, consider linking to it from the main `./AGENTS.md`.
