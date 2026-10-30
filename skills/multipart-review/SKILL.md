---
name: multipart-review
description: Use when asked to review a commit, change, code area, or project, including focused review assignments.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this review skill remains searchable without appearing in the default prompt.
  The surrounding review workflow always assigns coordination to an agent that did not create or modify the target. Direct-review mode relies on that invariant; do not add an author-review fallback that weakens independence.
---

> **Independent reviewer required:** A change must be reviewed by an agent that did not create or modify it.

# General Multipart Review

## Goal

Ensure a holistic review is completed reliably and efficiently using an applicable subset of focused reviews.

## Roles

By default, you own the overall review as the coordinating reviewer. Load
`multipart-review-coordination` to select applicable categories and decide
whether to review them directly or delegate them.

Act as a focused reviewer only when someone explicitly assigns you a bounded
review category within a multipart review and identifies its coordinating reviewer.
A requested focus, a category name, or loading a specialty skill does not
transfer overall review ownership to the requester.

The requester may not know this review process. Respect the requested review
target, but confirm wording that appears to change the process or narrow category
coverage before applying it. Do not infer overrides from casual wording. Follow
explicit, confirmed requester instructions within applicable higher-priority
requirements.

Follow all common instructions and load every skill assigned to your role.

## Standard Role Skills

- **Coordinating reviewer:** `multipart-review-coordination`
- **Architecture reviewer:** `multipart-review-architecture`
- **Judgment reviewer:** `multipart-review-judgment`
- **Maintainability reviewer:** `multipart-review-maintainability`
- **Skills reviewer:** `multipart-review-skills`
- **Prose reviewer:** `multipart-review-prose`
- **Rust style reviewer:** `multipart-review-rust-style`
- **Reliability reviewer:** `multipart-review-reliability`

## Custom Extension Skills

Additional skills with names starting with `multipart-review-` can be present and assigned.

## Skill Availability

If you cannot find the skill assigned to you, treat that as a
misconfiguration, abort the review and report it with a clear message.

## Single Coordinating Reviewer

Only one agent can be coordinating each multipart review and it must not be the same agent that created the code under review.

If another reviewer requests a review without making coordination ownership
clear, ask whether they are delegating overall coordination or a bounded review category
before starting another review process.

## Common Instructions

Do not modify the reviewed work. Report any required change as a finding for
the requester to address.

Do not compile or check the project, run its test suites or linters, or repeat
any other CI checks. Focus on reviewing the change itself. Small ad hoc probes
for a concrete review hypothesis are allowed.

Stay within your assigned role. A focused reviewer must not coordinate the whole review or redo another reviewer's assigned category.

Treat the coordinator's category boundaries as ownership boundaries. If you
notice a possible issue owned by another category, send the coordinator a short
lead with its location and suspected impact, then continue your assigned review.
Do not investigate the lead, gather a full case, or contact another focused
reviewer unless the coordinator explicitly asks you to help resolve missing or
conflicting evidence.

Send questions, blockers, and results to the coordinating reviewer when one
assigned the review to you; otherwise, send them directly to the requester.
Do not send an acknowledgment-only message unless the recipient requested one
or you need to confirm that you received the assignment.

Pre-existing problems and separable work that need attention but do not affect
acceptance of the review target are follow-ups, not findings. Report them in a
separate follow-up section without a `blocker` or `nit` classification, state
that they do not affect the verdict, and provide enough detail to track them.
Do not move work required for acceptance into follow-up.

## Reporting

Keep every message brief and outcome-focused. Report only:

- actionable findings,
- optional nits,
- substantive follow-ups that do not affect the verdict,
- questions or unknowns that block progress,
- decisions the recipient must make, and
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
