---
name: multipart-review-maintainability
description: Use when non-trivial code, test, or documentation changes need focused review for clarity, test quality, project-document synchronization, or future changeability, or when explicitly assessing those properties in existing code.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Some documentation overlap with Rust Style is intentional. Maintainability owns whether comments, rustdoc, tests, and project documentation make behavior understandable and sustainable; Rust Style owns the local form and precision of comments, rustdoc, and convention notes as part of code shape. Coordinators may narrow these boundaries for a specific review.
---

# Maintainability Review

Before starting, read the `multipart-review` skill.

## Goal

Keep the review target easy to understand, test, and update. Focus on clear code and contracts, useful tests, manageable change obligations, and synchronization with project documentation.

## Authority and scope

Report specific requested changes by location and outcome; provide exact wording only when the wording matters.

Own review of `AGENTS.md`, README files, testing documentation, and similar project docs in affected project and package roots. When applicable `AGENTS.md` instructions adopt Linked Specs, load `linked-specs` and `linked-specs-review` and perform that complete review. Otherwise follow the project's documentation conventions.

Maintainability identifies maintenance burdens and the outcomes needed to remove
them. Architecture owns broader restructuring; Judgment owns whether a different
approach is warranted. Route other-category discoveries as short leads through
the shared contract rather than investigating them independently.

## Review workflow

1. Identify the change or selected code area, affected packages, public or user-visible behavior, tests, and likely documentation impact.
2. Read applicable `AGENTS.md`, README files, and relevant design, requirements, testing, and security documentation.
3. With governing requirements established, perform the local comprehension pass below before following implementation details elsewhere.
4. Assess the effort required for a plausible follow-on change.
5. Review the testing strategy and tests.
6. Check project-document synchronization and likely drift points.
7. Report actionable findings.

## Code documentation

First try to understand the review target using its API documentation, comments, names, and immediate local context. This includes rustdoc (`///` and `//!`) for Rust. Record concrete questions before reading wider source. Governing documentation is part of this context; tracing distant implementation details is not. This tests whether the code explains itself rather than whether a reviewer can reverse-engineer it.

Apply proportionality. Public APIs, cross-module contracts, state machines, invariants, unsafe or async contracts, and user-visible behavior need explicit documentation. Small private helpers may be self-explanatory. Document concepts once at the most useful module, type, or item level instead of repeating them.

Check that documentation covers, where relevant:

- purpose, intended use, ownership, invariants, assumptions, and failure behavior
- relationships to nearby concepts that are not obvious
- examples and links that materially clarify use
- error, panic, safety, exception, and other language- or ecosystem-specific contracts
- async, cancellation, blocking, side effects, features, and configuration when they affect callers

If the reviewed code cannot be understood mostly from its documentation and local context, report a `blocker` with the exact confusion and needed outcome. Determine whether the correction is clearer code, missing contract documentation, or clarification of unresolved intent. Do not request comments that compensate for avoidably confusing structure. Continue other review areas as far as practical, but do not hide unclear intent behind source archaeology or a confident explanation.

## Future changes

Consider a plausible follow-on change grounded in the affected behavior, not a
speculative extension. Can a maintainer locate the relevant code, identify what
must change together, and verify the result? Flag hidden coupling, duplicated
knowledge, and order-dependent editing steps that create a concrete maintenance
burden. Prefer removing those obligations over merely documenting them. Do not
introduce generality for hypothetical future needs.

Do not expand the review into a project-wide audit. Report material incidental
maintainability problems as separate follow-ups when they do not affect
acceptance; keep acceptance-required corrections as findings.

## Testing

Read the nearest applicable testing strategy before reviewing individual tests. It should explain the test levels and boundaries, important fixtures or harnesses, and how the approach covers the component's important behavior and risks. Apply proportionality: a parent strategy or a short rationale may cover a simple package; request dedicated testing documentation only when the current guidance is insufficient.

Verify that the review target follows that strategy and has sufficient coverage.
When guidance is insufficient, identify the unresolved coverage decision: which
behavior, risk, test boundary, or harness choice lacks justification? Request
that decision and its durable explanation at the narrowest useful location.
Continue reviewing individual tests without claiming overall sufficiency; do
not invent a strategy to justify existing tests or request a generic document
merely to fill a gap in the file tree.

Treat tests as maintenance obligations, not inherently valuable additions.
Distinct coverage alone does not justify a test: the failure it catches must
matter enough to warrant maintaining it.
For each reviewed test or coherent parameterized group, identify the contract it
protects, a plausible failure it detects, and the value not already supplied by
relevant existing tests. Do not demand a written justification when this is
clear from the code. Report a `blocker` for demonstrably weak or redundant
additions, citing the ineffective assertion or overlapping coverage; request
removal, consolidation, or replacement rather than more test volume. Apply the
same value assessment to changed or otherwise relevant pre-existing tests and
affected nearby tests; do not retain them merely because they already exist.
Recommend removing low-value existing tests, reporting separable cleanup as
non-blocking follow-ups under the shared contract rather than widening the
review into a suite-wide audit. Check that reviewed tests:

- protect meaningful behavior, contracts, regressions, invariants, or important edge cases
- fail for the right reason when behavior is removed, inverted, too permissive, or too strict
- make purpose clear and use specific assertions that match it
- survive behavior-preserving refactoring rather than locking in private structure or mock plumbing
- use the right test level and fit established test organization
- identify the bug or behavior protected by regression coverage
- remain deterministic, readable, and isolated
- add distinct value instead of duplicating existing coverage
- cover important error, boundary, and user-visible cases

Default to recommending removal of tests that merely assert a constant's current
value, repeat literal defaults, round-trip a trivial getter and setter, or check
straight-line assignments and delegation without meaningful decisions or failure
behavior. This applies even when the test is pre-existing, passes, and supplies
unique coverage. Such tests often just restate the implementation and require
matching edits without catching a consequential mistake. Name that concrete
burden; do not demand replacement coverage for trivial behavior.

Keep an exception only for a concrete, consequential risk, such as an externally
mandated wire value or an established compatibility requirement whose violation
would break consumers. Explain that risk, not merely that the assertion
"protects a contract," "could catch a regression," or would fail if the code
changed. A historical bug matters only when the test protects against a
meaningful recurrence. Test length and implementation simplicity alone do not
settle value, but do not invent hypothetical risks to defend basic assertions.

Check where expected results come from. A test should not merely repeat the
implementation's calculation or use the behavior under test to construct its
own expected answer. Prefer independently justified examples or properties, and
identify a plausible wrong implementation the test would reject. A carefully
chosen literal example may suffice; do not demand a second implementation or
heavy test machinery. Check that fixtures and doubles do not supply the
behavior the test claims production performs. A negative test must reach the
intended check rather than pass because another check rejects first. For bug
regressions, assess available evidence that the test would fail for the bug;
when that evidence is missing, identify the uncertainty and request targeted
validation only if it affects acceptance. Do not require a historical run by
default.

Prefer the smallest suite that preserves confidence in consequential behavior.
Delete low-value tests; replace weak tests only when the behavior warrants
coverage, and merge overlapping cases instead of adding volume. Before
requesting deletion or consolidation, identify which failure modes and relevant
configurations remain covered, or why their coverage is unnecessary. Do not
reject a static check, snapshot, ordering assertion, or slow test solely for
its form when it independently protects a meaningful contract. Treat excessive
mocking, snapshots without a focused contract, assertion-free tests, and vague
success checks skeptically. Coverage percentage and passing status do not prove
test value.

Question production exports, flags, wrappers, and injection hooks added only
for tests. Prefer an existing boundary when it provides comparable confidence.
Require a concrete need for seams that make time, scheduling, faults, or other
inaccessible behavior deterministic; do not expose private details merely to
assert them.

## Project documentation and drift

Search for affected feature names, configuration keys, commands, APIs, protocol terms, and user-visible strings. Check relevant README and package or crate docs, examples, help and command references, configuration docs, migration notes, specifications, and release documentation. User-visible behavior and workflows must stay synchronized with the docs users actually encounter.

Do not update documentation merely to make an unintended behavior change look
deliberate. When intent is unclear or code and documentation disagree without
an established resolution, ask for clarification rather than assuming the code
is authoritative.

Where duplication is likely to drift, prefer one authoritative explanation and
links from secondary locations. Remove unnecessary duplication; request update
reminders only when duplicated representations serve a concrete purpose and
cannot reasonably share a source. Prefer stable anchors and do not create noisy
cross-references. Document durable testing or documentation-ownership decisions;
do not turn routine expectations into design records.

As a final pass, identify any project guidance future maintainers need because
of the review target, even when the review has no blocking findings. Request no
new documentation when existing guidance and code already explain what matters.

## Findings

Follow the multipart review reporting contract instead of the response format
in `linked-specs-review`. Report its results only when actionable. For each
finding, identify the concrete comprehension, testing, or future-change burden
that warrants the requested outcome.
