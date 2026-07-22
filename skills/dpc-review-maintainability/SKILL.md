---
name: dpc-review-maintainability
description: Use when changes or existing code need focused review of code clarity, test quality, project-document synchronization, or long-term updateability.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
---

# Maintainability Review

First read `dpc-general-multipart-review` for shared role and process instructions.

## Goal

Keep the review target easy to understand, test, and update. Focus on code documentation, useful tests, and synchronization with project documentation.

## Authority and scope

Do not edit files. Report specific requested changes by location and outcome; provide exact wording only when the wording matters.

Own review of `AGENTS.md`, README files, testing documentation, and similar project docs in affected project and package roots. When applicable `AGENTS.md` instructions adopt Linked Specs, load `linked-specs` and `linked-specs-review` and perform that complete review. Otherwise follow the project's documentation conventions.

Stay within maintainability.

## Review workflow

1. Identify the change or selected code area, affected packages, public or user-visible behavior, tests, and likely documentation impact.
2. Read applicable `AGENTS.md`, README files, and relevant design, requirements, testing, and security documentation.
3. Perform the documentation-first comprehension pass below before using wider source context.
4. Review the testing strategy and tests.
5. Check project-document synchronization and likely drift points.
6. Report actionable findings.

## Code documentation

First try to understand the review target using its API documentation, comments, names, and immediate local context. This includes rustdoc (`///` and `//!`) for Rust. Record confusion before reading wider source. This tests whether the code explains itself rather than whether a reviewer can reverse-engineer it.

Apply proportionality. Public APIs, cross-module contracts, state machines, invariants, unsafe or async contracts, and user-visible behavior need explicit documentation. Small private helpers may be self-explanatory. Document concepts once at the most useful module, type, or item level instead of repeating them.

Check that documentation covers, where relevant:

- purpose, intended use, ownership, invariants, assumptions, and failure behavior
- relationships to nearby concepts that are not obvious
- examples and links that materially clarify use
- error, panic, safety, exception, and other language- or ecosystem-specific contracts
- async, cancellation, blocking, side effects, features, and configuration when they affect callers

If the reviewed code cannot be understood mostly from its documentation and local context, report a `major` finding with the exact confusion and needed clarification. Continue other review areas as far as practical, but do not hide unclear intent behind source archaeology or a confident explanation.

## Testing

Read the nearest applicable testing strategy before reviewing individual tests. It should explain the test levels and boundaries, important fixtures or harnesses, and how the approach covers the component's important behavior and risks. Apply proportionality: a parent strategy or a short rationale may cover a simple package; request dedicated testing documentation only when the current guidance is insufficient.

Verify that the review target follows that strategy and has sufficient coverage. If the strategy is missing or inadequate, request the needed documentation before claiming that individual tests are sufficient; do not invent a strategy to justify existing tests.

Review changed or otherwise relevant tests and affected nearby tests. Check that they:

- protect meaningful behavior, contracts, regressions, invariants, or important edge cases
- fail for the right reason when behavior is removed, inverted, too permissive, or too strict
- make purpose clear and use specific assertions that match it
- survive behavior-preserving refactoring rather than locking in private structure or mock plumbing
- use the right test level and fit established test organization
- identify the bug or behavior protected by regression coverage
- remain deterministic, readable, and isolated
- add distinct value instead of duplicating existing coverage
- cover important error, boundary, and user-visible cases

Prefer the smallest suite that preserves confidence. Replace weak tests, merge overlapping cases, and delete redundant tests instead of adding volume. Treat excessive mocking, snapshots without a focused contract, assertion-free tests, and vague success checks skeptically. Coverage percentage and passing status do not prove test value.

## Project documentation and drift

Search for affected feature names, configuration keys, commands, APIs, protocol terms, and user-visible strings. Check relevant README and package or crate docs, examples, help and command references, configuration docs, migration notes, specifications, and release documentation. User-visible behavior and workflows must stay synchronized with the docs users actually encounter.

Do not document behavior whose intent is unclear; ask for clarification first.

Where duplication is likely to drift, identify the source of truth and request a useful link or update reminder from secondary docs, tests, or `AGENTS.md`. Prefer stable anchors and do not create noisy cross-references. Document durable testing or documentation-ownership decisions; do not turn routine expectations into design records.

As a final pass, identify any project guidance future maintainers need because of the review target, even when the review has no blocking findings.

## Findings

For each finding, report severity (`major`, `warning`, `info`, or `nit`), location, evidence, and the requested outcome.

Use `major` when changed code cannot be understood from docs, tests are misleading or useless, or important user/project docs are stale. Use `warning` for missing-but-obvious docs/tests/cross-references. Use `info` or `nit` for minor clarity improvements.

## Response format

Respond with:

1. **Context checked:** instructions, project docs, code, and tests reviewed.
2. **Code documentation:** comprehension gaps and needed docs/comments.
3. **Testing:** strategy fit, test quality, and coverage gaps.
4. **Project documentation:** synchronization, specification results, and useful drift prevention; include all output required by `linked-specs-review` when applicable.
5. **Findings:** actionable issues with severity and requested outcome.

If there are no findings, state what docs, tests, and project docs were checked and why the change is maintainable.
