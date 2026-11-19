---
name: multipart-review-common
description: Use when asked to review a commit, change, code area, or project.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this review skill remains searchable without appearing in the default prompt.
  Direct-review mode assumes that the surrounding workflow assigns coordination to an agent that did not create or modify the target. This keeps the review independent of the author.
---

## Overview

In a multipart review, a dedicated agent acts as the main coordinating reviewer.
It assesses the code, change, or project, selects the necessary focused reviews,
conducts them itself or delegates them to review agents, and aggregates the findings.

## Roles

Act as a focused reviewer only when the main coordinating reviewer explicitly
assigns you a review category within a multipart review.

By default, you own the overall review as the main coordinating reviewer. Load
`multipart-review-coordination` to select applicable categories and decide
whether to review them directly or delegate them.

The requester may not know the multipart review process. Consider their review
intentions as context when making decisions about the process,
but do not infer overrides to the process from casual wording.

Confirm explicit wording that appears to change the process or narrow category
coverage before applying it. Follow explicit, confirmed requester instructions
within applicable higher-priority requirements.

## Skills

Only load skills relevant to you.

- **Common instructions:** `multipart-review-common`
- **Coordinating reviewer:** `multipart-review-coordination`

### Standard Focused Categories

- **Architecture reviewer:** `multipart-review-architecture`
- **Judgment reviewer:** `multipart-review-judgment`
- **Maintainability reviewer:** `multipart-review-maintainability`
- **Skills reviewer:** `multipart-review-skills`
- **Prose reviewer:** `multipart-review-prose`
- **Rust style reviewer:** `multipart-review-rust-style`
- **JavaScript and TypeScript style reviewer:** `multipart-review-javascript-typescript-style`
- **Reliability reviewer:** `multipart-review-reliability`

### Custom Extension Skills

Project extensions with names starting with `multipart-review-` follow the same
selection rules as standard categories. See `multipart-review-coordination`.

## Skill Availability

If you cannot find the skill assigned to you, treat that as a misconfiguration.
Abort the review as failed and report the missing skill.

## Common Instructions

Do not modify the reviewed work. Report any required change as a finding for
the requester to address.

Do not compile or check the project, run its test suites or linters, or repeat
any other CI checks. Focus on reviewing the change itself. Small ad hoc probes
for a concrete review hypothesis are allowed.

Treat the coordinator's category boundaries as ownership boundaries. If you
notice a possible issue owned by another category, send the coordinator a short
lead with its location and suspected impact, then continue your assigned review.
Do not investigate the lead, gather a full case, or contact another focused
reviewer unless the coordinator explicitly asks.

Send questions, blockers, and results to the coordinating reviewer when one
assigned the review to you; otherwise, send them to the requester.
Do not send an acknowledgment-only message unless the recipient requested one.

Pre-existing problems and separable work that need attention but do not affect
acceptance of the review target are follow-ups, not findings. Report them in a
separate follow-up section without a `blocker` or `nit` classification, and state
that they do not affect the verdict.

## Reporting

Keep every message brief and outcome-focused. Report only:

- actionable findings,
- optional nits,
- substantive follow-ups that do not affect the verdict,
- questions or unknowns that block progress,
- decisions the recipient must make,
- material decision records required by a focused review, and
- final status.

Include only the evidence and context needed to act. Do not narrate the review,
list inspected files or completed checks, recap the assignment, enumerate clean
categories, or explain why nothing was found. Omit empty sections. If there are
no blockers or outstanding decisions, the result is `PASS` even when reporting
nits. Otherwise, the result is `FAIL`.

Every final review result must identify the exact reviewed target and state the
result, even when the recipient already has that context. For change reviews,
list every reviewed change ID. Use at least:

```text
I reviewed changes {change IDs} you requested, and the result is: PASS.
```

Use `FAIL` in the same sentence when blockers or outstanding decisions remain.
Never send a bare `PASS` or `FAIL`. For a review of existing code without
change IDs, replace `changes {change IDs}` with a concise, unambiguous target
description.

Classify every finding as either a `blocker` or `nit`. A blocker requires a
change, answer, or decision before acceptance. A nit is optional polish: it
never prevents `PASS` and requires no fix, reply, or re-review. Do not use other
severity levels.

For each finding, include its classification, location, concrete issue, and
requested outcome, plus any category-specific details required by the focused
skill.
