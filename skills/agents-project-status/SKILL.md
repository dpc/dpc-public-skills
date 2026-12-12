---
name: agents-project-status
description: Use when reading or writing AGENTS.project-status.md or adapting engineering decisions to a project's audience, maturity, compatibility needs, or risk.
---

# Project status

Check `./AGENTS.project-status.md` at the project root for context:

```text
kind: infra, code
audience: personal
maturity: production
compatibility: none
criticality: high
```

Write one `key: value` per line. Use lowercase kebab-case names. Separate list
items with commas and order them from most to least important. Add keys and
values as needed. Omit unknown fields and treat missing fields as unknown.

- `kind`: What the project contains: `infra` (declarative infrastructure),
  `code`, `prompts` (including skills), `docs`, `data`, `research`, `assets`.
- `audience`: Tailor documentation and portability to intended users:
  `personal` (the author), `internal` (a known group), `public` (anyone).
  Source visibility is separate.
- `maturity`: Match the project's stage: explore an idea (`experiment`),
  build for lasting use (`development`), protect existing deployments
  (`production`), prioritize upkeep (`maintenance`), or preserve history (`archived`).
- `compatibility`: `none` (no guarantees), `best-effort` (avoid breakage
  when practical), `strict` (preserve established guarantees).
- `criticality`: Scale verification and recovery planning to the cost of failure:
  `low` (cheap to recover), `normal` (disruptive), `high` (serious harm or irreversible loss).

Consider each field on its own. For a personal backup project with the status
above, skip generalizing for other users and verify that you can still restore
existing backups.
