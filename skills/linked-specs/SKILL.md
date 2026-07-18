---
name: linked-specs
description: Use whenever working with Linked Specs or artifacts they govern in a project that adopts the convention, including when discovering, interpreting, using, or referencing records.
user-invocable: true
editor-notes: Keep this core skill short; put detailed record mechanics in the updating and review skills.
---

# Linked Specs

Linked Specs keeps important project knowledge in small, current, interlinked Markdown records. Each record has a human-readable ID, occupies one file, and can be cited from specs, code, tests, reviews, and discussions.

Linked Specs describe the current project state and should normally agree with the code. During deliberate gradual change, an optional `## Status` section can explain known current deviations. They are not a historical archive, issue tracker, implementation plan, changelog, or catalog of every implementation detail.

`linked-specs-updating` covers creating and changing records. `linked-specs-review` covers reviewing records and checking code against them.

## Records

Records use a `<TYPE>-<short-slug>.md` filename and begin with `# <TYPE>-<short-slug>: Title`.

- `ARCH-*` describes system shape, boundaries, relationships, flows, and architectural invariants.
- `DECISION-*` records major choices, rationale, tradeoffs, and decision authority.
- `REQ-*` records externally imposed product, business, legal, regulatory, interoperability, or stakeholder obligations.
- `SPEC-*` describes cohesive functionality and behavior.

Additional skills may describe non-standard Linked Specs record types and their conventions.

Records normally live in a `specs/` directory within the project or package they govern. Their natural scope is the parent of that `specs/` directory and its descendants, though records may link across scopes.

## Using records

Relevant records form part of the context for artifacts they govern. Records need no index: IDs appear in filenames, Markdown links, code, and tests, so basic filesystem or text search (`find`, `grep`, or `rg`) locates both records and references. Links expose governing constraints and affected dependents.

Treat records as current project knowledge, not unquestionable authority. If code and a record disagree, determine which is wrong rather than assuming either one is authoritative. Raise unclear intent and strong reasons to challenge a decision or requirement instead of silently ignoring it.

Code and test references use record IDs where they provide useful rationale or traceability, not as ceremonial labels on self-explanatory implementation.
