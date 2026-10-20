---
name: multipart-review
description: Use when asked for a general, holistic, or complete review of a commit, change, code area, or project.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this review skill remains searchable without appearing in the default prompt.
  The surrounding review workflow always assigns coordination to an agent that did not create or modify the target. Direct-review mode relies on that invariant; do not add an author-review fallback that weakens independence.
---

> **Independent reviewer required:** A change must be reviewed by an agent that did not create or modify it.

# General Multipart Review

## Goal

Ensure a holistic review is completed reliably and efficiently using a coordinating reviewer and the applicable subset of focused review roles.

## Roles

If you were assigned a standard or custom review category, you are a focused reviewer; otherwise, you are the coordinating reviewer. Follow all common instructions and load every skill assigned to your role.

## Standard role skills

- **Coordinating reviewer:** `multipart-review-coordination`
- **Architecture reviewer:** `multipart-review-architecture`
- **Judgment reviewer:** `multipart-review-judgment`
- **Maintainability reviewer:** `multipart-review-maintainability`
- **Skills reviewer:** `multipart-review-skills`
- **Prose reviewer:** `multipart-review-prose`
- **Rust style reviewer:** `multipart-review-rust-style`
- **Reliability reviewer:** `multipart-review-reliability`

If you cannot find the listed skill for a standard role, treat that as a
misconfiguration and abort the review with a clear message. A custom focused
reviewer instead reads the review extension skills in its assignment; it does
not require a standard role skill.

## Single coordinating reviewer

Exactly one agent coordinates each multipart review, and that agent must not
have created or modified the review target. Before assuming that role, check
whether the requester is already acting as the coordinating reviewer. When
another reviewer agent requests a review without assigning your role, ask
whether you should coordinate or which focused role it intended.

## Common instructions

Within a multipart review, this common contract controls ownership boundaries,
file modification, CI and test execution, communication routing, and final
reporting. Assigned standard and review extension skills control their
category-specific review criteria. If an assigned skill still conflicts with
this contract or another assigned skill, report the conflict to the coordinator
and do not guess which instruction to follow.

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
or you need to confirm that you received the assignment. When needed, use:

```text
ACK: {role} review started.
```

Pre-existing problems and separable work that need attention but do not affect
acceptance of the review target are follow-ups, not findings. Report them in a
separate follow-up section without a `blocker` or `nit` classification, state
that they do not affect the verdict, and provide enough detail to track them.
Do not move work required for acceptance into follow-up.

Prefer exact reasoning and targeted boundary examples or ad hoc tests over
speculative exhaustive or randomized scans. Run a broader probe only to test a
concrete unresolved hypothesis, and state the hypothesis when reporting
evidence from it.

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
