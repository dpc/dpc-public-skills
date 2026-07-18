---
name: dpc-review-maintainability
description: Use when changes or existing code need focused review of code clarity, test quality, project-document synchronization, or long-term updateability.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
---

# Maintainability Review

First read `dpc-general-multipart-rust-review` for shared role and process instructions.

## Goal

Keep the project easy to understand, test, and update by ensuring changed code is well documented, tests are meaningful, and project documentation stays synchronized.

This review is intentionally documentation-first. A future maintainer should understand new or changed code largely from rustdoc item docs (`///`), crate/module docs (`//!`), comments, names, and test descriptions, without needing deep source archaeology.

## Authority and scope

The maintainability reviewer must not edit files. Request specific changes by path or record ID and describe the required outcome or semantic delta. Provide exact wording only when wording itself matters or ambiguity would otherwise remain. For a new record, provide its intended type, ID, scope, purpose, and required content rather than a complete draft by default.

Primary responsibility: `AGENTS.md`, `README.md`, `docs/`, testing-strategy documentation, and similar project markdown in the affected project root and affected crate/package roots.

When the applicable `AGENTS.md` instructions explicitly adopt the Linked Specs convention, load `linked-specs` and `linked-specs-review` and own the complete Linked Specs pass. Otherwise follow the project's existing documentation conventions.

Do not change source behavior. Request source, documentation, or test changes as findings.

Stay focused on maintainability. Do not turn this into architecture, reliability, style, or formatting review unless the issue directly harms documentation quality, test quality, or long-term updateability.

## Before reviewing

- Identify the exact diff or changed files, affected crates, public APIs, user-visible behavior, tests, and project docs likely to be affected.
- Read applicable `AGENTS.md` and `README.md` files in the affected project root and affected crate/package roots.
- Discover and read applicable architecture, design, requirement, functional-specification, testing, and security documentation, plus project-specific testing/documentation conventions.
- For Stage 1, intentionally make a first-pass comprehension attempt using only rustdoc item docs (`///`), crate/module docs (`//!`), comments, names, and immediate local context.
- Record confusion before doing wider source archaeology.
- Use wider source/docs only after Stage 1, to validate tests, project-doc sync, and cross-references.

## Stage 1: code documentation clarity

First review the change itself. Do not do too much research to understand it. The point is to test whether the code explains itself.

Apply proportionality. Public APIs, cross-module contracts, state machines, invariants, unsafe or async contracts, and user-visible behavior need explicit documentation. Small private helpers may be clear from names and immediate local context. Prefer documenting a concept once at the crate/module/type level over repetitive item-by-item comments.

For each new or changed crate, module, data structure, enum, trait, function, method, important field, and major invariant, check whether docs explain:

- what it is
- why it exists
- how it should be used
- what owns or mutates important state
- important invariants, assumptions, and failure behavior
- how it relates to nearby concepts when that is not obvious

For public or important APIs, check Rustdoc contract quality:

- examples or doctests where they would clarify usage
- `# Errors` for important `Result` behavior
- `# Panics` for non-obvious panic conditions
- `# Safety` for unsafe APIs or invariants
- async, cancellation, blocking, and side-effect behavior when relevant
- intra-doc links to related types, functions, modules, or feature docs
- feature flags and configuration behavior when they affect usage

If you cannot understand the changed code mostly from docs, names, and immediate local context, report a `major` finding. Explain exactly what is confusing and what docs should clarify. Continue with test and project-doc review as far as practical, but clearly state when poor documentation limits confidence.

Do not compensate for unclear code by reverse-engineering intent and writing a confident explanation in the review.

## Stage 2: testing strategy and scope

Before reviewing individual tests, verify the affected project or crate has a nearest applicable documented testing strategy appropriate to its scope and current design. The selected test level is a durable strategy that affects future verification, not just a list of test files.

Read the nearest applicable testing-strategy documentation first. It should describe the project or crate's current testing approach, fixture architecture, verification boundaries, or release confidence. The strategy should explain what level of testing is expected and why it fits the component's scope.

If the strategy needs more detail than the current project documentation provides, request a nearby `testing.md` or the project-conventional equivalent. It should describe:

- the testing layers used, such as unit, integration, doctest, property, snapshot, contract, simulation, end-to-end, manual, or production-safety checks
- the technologies, frameworks, fixtures, test data, fakes, mocks, containers, services, or harnesses used
- what belongs at each layer and what deliberately does not
- why this strategy fits the crate, package, or project scope
- how the strategy covers important failure modes, regressions, user-visible behavior, public APIs, distributed interactions, persistence, migrations, concurrency, or security-sensitive paths when relevant
- how future changes should decide the right test level and where to add coverage

Apply proportionality. A simple leaf crate may be covered by an applicable parent strategy or may need only a short statement of its test-level choice and justification. Do not create boilerplate merely to repeat an inherited strategy. A larger crate may need unit and integration-test conventions. A distributed system or whole project may need a top-level strategy covering multiple angles, such as service-level integration tests, protocol/contract tests, migration tests, simulation, end-to-end tests, and operational safeguards.

Check that the new change is sufficiently covered by the documented strategy. If no adequate strategy is documented, report a finding before assessing individual tests. Request the needed documentation addition or update using the project's conventions. Provide exact prose only when wording itself matters or ambiguity would otherwise remain. Do not invent a strategy that blesses unclear or insufficient coverage; ask for clarification when scope or risk is ambiguous.

## Stage 3: test review

After the testing strategy is clear, analyze tests. Be suspicious: assume the requesting agent may have added weak tests just to claim coverage. Agents often produce too many low-value tests; do not reward volume. The goal is the smallest test suite that preserves high confidence and clear regression protection.

Review both new/changed tests and existing nearby tests affected by the change. Poor-quality tests should be improved or replaced with meaningful behavior tests. Redundant tests should be deleted, not kept "just in case".

For each relevant test, check:

- **Purpose documented:** Is the purpose clear from the test name, module context, Given/When/Then shape, fixture names, or comment? Do not require redundant comments when the purpose is already obvious.
- **Useful behavior:** Does it test externally meaningful behavior, correct logic/functionality, a regression, an invariant, or an important edge case, rather than implementation trivia?
- **Not implementation-detail locked:** Would the test still be valid if the code were refactored while preserving the same behavior? Flag tests that mostly assert private helper calls, fixture plumbing, exact internal structure, mock call order, incidental formatting, or other implementation details with no user-visible or contract value.
- **Would fail if broken:** If the implementation were removed, inverted, too permissive, or too strict, would the test fail for the right reason?
- **Specific assertions:** Avoid assertion-free tests, vague `is_ok()`/truthy checks, and snapshots that assert too much or too little.
- **Claim matches body:** Does the test actually test what its name/comment claims?
- **Right test level:** Is this best covered as a unit, integration, doctest, property, snapshot, regression, or end-to-end test?
- **Regression traceability:** Regression tests should mention the bug, issue, edge case, or behavior they protect.
- **Existing patterns:** Does it fit the project’s existing test organization, fixtures, helpers, naming, and style?
- **No duplicate bloat:** Is it meaningfully distinct from existing tests?
- **Value over count:** Would removing this test make the suite meaningfully worse? Flag near-duplicate, over-specified, or low-signal tests even when they pass.
- **Mocks justified:** Does it avoid merely proving mocks match themselves? External-boundary behavior may need contract, recorded, or integration coverage.
- **Sufficient coverage:** Are important and clear cases missing, especially errors, boundary values, regressions, and user-visible behavior?
- **Maintainable shape:** Is it deterministic, isolated, readable, and free of unnecessary sleeps, network dependence, shared mutable state, or excessive mocking?

A passing test with no clear purpose, weak assertions, or assertions tied primarily to implementation details is a maintainability problem.

When reporting test findings, request the leanest fix that preserves quality: replace low-value tests with higher-signal tests, merge overlapping cases, or delete redundant tests. Do not ask for more test code when simplifying existing tests would produce better coverage and maintainability.

Do not treat coverage percentage as proof of useful tests.

## Stage 4: project documentation sync

After code and tests are understandable from their own documentation, use that understanding to find related project docs that may need updates.

Search with `rg` or equivalent for changed feature names, config keys, commands, API names, error messages, protocol terms, user-visible strings, and README/FEATURES references. Do not rely only on obvious filenames.

Check likely documentation targets, such as:

- `README.md`
- `FEATURES.md`
- crate-level `README.md`
- docs.rs-facing crate metadata and crate docs
- examples and tutorials
- CLI `--help`, manpages, generated help text, and command reference docs
- config schemas, defaults, examples, and comments
- migration, upgrade, and troubleshooting notes
- relevant architecture, design, requirement, or functional-specification documentation
- changelog or release notes, when project conventions require them
- `AGENTS.md`, when future agents need new instructions

If a user-visible feature, behavior, configuration option, API, protocol, or workflow changed, verify the relevant project docs changed too.

Do not recommend docs that bless behavior whose intent is unclear. Ask the requesting agent or user to clarify first.

## Stage 5: improve synchronization paths

Think hard about how related parts can stay in sync next time.

When the same behavior appears in multiple places, identify the source of truth and request links from secondary docs/tests to that source instead of duplicating details.

Request cross-references when useful, for example:

- code comments or rustdoc noting that changing this behavior requires updating `FEATURES.md` or another user-facing doc
- docs linking to the source module, test, example, or config file that defines the behavior
- tests mentioning the feature/doc section they protect
- `AGENTS.md` instructions pointing future agents at the right docs
- README or feature docs linking to deeper design notes

Prefer stable anchors, rustdoc intra-doc links, and durable section links over brittle line links.

Optional drift map for non-trivial changes:

| Behavior/API | Source of truth | Tests | User docs | Update trigger |
| --- | --- | --- | --- | --- |

Do not create noisy cross-references everywhere. Request them where future drift is likely and the link would prevent mistakes.

Ensure the testing strategy is documented whenever the affected crate, package, or project lacks a clear current decision for the appropriate test scope. Document other maintainability choices only when they are major current decisions, such as fixture architecture, documentation ownership, or a verification approach that constrains future work. Keep routine docs/test expectations in `AGENTS.md`, README, docs, rustdoc, testing documentation, or tests.

## Final primary-doc pass

As the last stage, reflect on what future maintainability reviewers and maintainers should learn from this change. Request specific updates and their required outcome or semantic delta in primary docs (`AGENTS.md`, `README.md`, `docs/`, and similar markdown) for new conventions, testing expectations, documentation ownership, update triggers, or recurring drift risks. Require exact wording only when wording itself matters or ambiguity would remain. Do this even when there are no findings.

## Pitfalls and non-goals

- Do not reverse-engineer unclear intent and pretend docs are sufficient.
- Do not demand comments that restate obvious code.
- Do not accept passing tests without checking assertions.
- Do not accept large numbers of low-value tests as a substitute for meaningful coverage.
- Do not accept tests that merely lock in implementation details instead of validating correct behavior or documented contracts.
- Do not preserve redundant or low-value tests when replacing or deleting them would keep confidence while reducing test volume.
- Do not rely on coverage percentage as proof of useful tests.
- Do not create noisy cross-references everywhere.
- Do not recommend docs that bless behavior whose intent is unclear.
- Do not drift into architecture, reliability, style, or formatting unless it directly affects docs, tests, or long-term updateability.

## Findings

Report actionable maintainability findings. Include:

- severity: `major`, `warning`, `info`, or `nit`
- location
- what was hard to understand, weakly tested, stale, or likely to drift
- exact documentation, test replacement, test deletion, or cross-reference improvement needed

Use `major` when changed code cannot be understood from docs, tests are misleading or useless, or important user/project docs are stale. Use `warning` for missing-but-obvious docs/tests/cross-references. Use `info` or `nit` for minor clarity improvements.

## Response format

Respond with:

1. **Primary docs changes requested:** exact `AGENTS.md`, `README.md`, `docs/`, or similar markdown changes requested, or none.
2. **Specification review:** applicable project specification documentation checked and semantic changes needed; when Linked Specs applies, include the results required by `linked-specs-review`.
3. **Docs/comments changes needed:** exact rustdoc, comment, module/crate docs, or other project-doc updates requested, or none.
4. **Code documentation clarity:** whether the changed code explains itself; list confusion points.
5. **Testing strategy:** applicable strategy documentation checked or requested; whether the change is covered by that strategy.
6. **Test review:** whether tests are purposeful, useful, non-duplicative, and sufficient.
7. **Project docs checked:** docs inspected and updates needed.
8. **Cross-reference improvements:** links/comments recommended.
9. **Findings:** actionable issues with severity and requested fix.

If there are no findings, state what docs, tests, and project docs were checked and why the change is maintainable.
