---
name: multipart-review-reliability
description: Use when a change may materially affect production behavior, security or trust boundaries, failure handling, concurrency, resource use, persistence, or operations, or when explicitly assessing those risks in existing code.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Some subject overlap with Architecture is intentional. Reliability owns detailed runtime correctness, failure behavior, safety, and resource consequences; Architecture owns higher-level system shape, integration, placement, and ownership across components. Coordinators may narrow these boundaries for a specific review.
---

# Reliability Review

Before starting, read the `multipart-review` skill.

## Goal

Ensure the change behaves correctly and safely in its real deployment context: who runs it, where it runs, under what configuration, with what trust boundaries, and with what thread/concurrency model.

A reliability reviewer needs the project context material to the selected risks.
Block only when a missing fact could materially change the reliability
conclusion; otherwise mark it as not applicable or state the limited assumption
and continue.

## Authority and scope

Primary documentation responsibility: `SECURITY.md` in the affected project root
and affected package or crate roots. Follow the project's documentation
conventions. For documentation requests, identify the missing knowledge, its
location, and the required semantic update. Provide exact wording only when
wording matters; do not draft complete files by default.

Stay focused on reliability: correctness under real conditions, security, trust boundaries, panic robustness, performance cliffs, resource bounds, concurrency, unsafe behavior, production readiness, and verification of primary risks.

Reliability checks whether runtime paths enforce required properties under
realistic conditions. Architecture owns where obligations belong and whether
interfaces give their owners the means to fulfill them. Maintainability owns
whether tests and explanations remain understandable and useful. Request targeted
evidence for concrete risks here; route other-category discoveries as short leads
through the shared contract rather than repeating those reviews.

## Review workflow

1. Identify the review target: changed files, affected packages or crates, runtime/deployment context, public entry points, inputs, outputs, side effects, and tests.
2. Read relevant `AGENTS.md`, `README.md`, and `SECURITY.md` files, plus applicable documentation for runtime context, architecture, design decisions, requirements, testing strategy, deployment, and touched source areas.
3. Check the documentation ownership and discovery rules below.
4. Identify the few primary threats or reliability risks for this change or selected code area; do not produce a generic long list.
5. Resolve the context material to those risks using the required-context pass below.
6. Trace primary failure scenarios through partial progress and recovery.
7. Assess safeguards, supporting evidence, residual risks, and any required acceptance decisions.
8. Review code for the usual reliability suspects.
9. Perform the final documentation pass and report actionable results.

## `AGENTS.md` rule

For every `SECURITY.md` found or created, ensure the same-directory `AGENTS.md` exists and lists that `SECURITY.md` as required reading for future agents.

Do not dump security or reliability content into `AGENTS.md`; it should point to the security/reliability doc. If project conventions discourage creating a new `AGENTS.md`, report the gap instead.

## `SECURITY.md` responsibility

The reliability reviewer is responsible for keeping root and affected package or crate `SECURITY.md` files useful and current.

Root `SECURITY.md` should cover project-wide runtime context, global trust boundaries, deployment assumptions, sensitive data, and cross-cutting reliability/security rules.

Package- or crate-level `SECURITY.md` should exist when an affected component has distinct runtime assumptions, public API consumers, unsafe or concurrency invariants, persistence/network/subprocess boundaries, or primary risks not adequately covered by the root doc. Prefer links over duplication.

A useful `SECURITY.md` should document:

- process model: CLI, daemon, server request path, background worker, build script, proc macro, test-only code, library, extension, plugin, embedded target, etc.
- who runs it and who can influence its inputs
- supported setups, operating environments, target platforms, feature flags, configuration, permissions, and deployment assumptions
- expected use-cases and important non-goals
- trust boundaries: user input, files, network, subprocesses, IPC, plugins/extensions, provider APIs, databases, config, secrets, dependencies
- privilege model: user permissions, sandboxing, filesystem/network access
- sensitive data and secrets handled or explicitly not handled
- thread/concurrency/runtime model: sync, async runtime, tasks, channels, locks, process boundaries
- expected failure behavior, recovery, retry, timeout, shutdown, degraded mode, rollout, rollback, and migration expectations
- external dependencies and their failure behavior
- compatibility expectations for public APIs, protocols, and persisted formats
- performance/resource assumptions and known cliffs
- primary threats and safeguards/tests that protect them
- known deficiencies, accepted risks, and areas needing care in future changes

Keep `SECURITY.md` concise and review-oriented. Do not turn it into a vulnerability disclosure policy or operational runbook unless the project wants that.

Do not request `SECURITY.md` updates that bless risky behavior without flagging the underlying risk. Do not invent assumptions to fill gaps.

Keep sources of truth distinct and link them instead of duplicating prose. Architecture documentation owns system and component structure, interfaces, ownership, and mutation authority. Design-decision documentation owns the rationale and authority of durable choices. Testing-strategy documentation owns overall test layers and conventions. `SECURITY.md` owns all security-relevant trust boundaries, the threat and failure model, privileges, secrets, concrete safeguards and evidence, residual risks, and revisit triggers; link to architectural structure rather than duplicating it.

## Required context

Before making reliability judgments, answer the questions below that are
material to the selected primary risks. Mark irrelevant questions as not
applicable; do not require documentation merely to fill every category.

- Is this code public-facing, user-facing, internal, build-time, test-only, or library code?
- What data, secrets, privileges, or resources can it access?
- What input is trusted, untrusted, or semi-trusted?
- What can fail in the environment?
- What concurrency/thread model applies?
- What are the expected scale and performance constraints?
- What compatibility, migration, rollback, or persisted-state expectations apply?
- What would be the worst plausible failure?

Ask the exact question whose answer could materially change the conclusion.
Resolve it from authoritative documentation, source/configuration evidence, or
the appropriate decision-maker, routing questions through the shared contract.
If it remains unanswered, report a `blocker` titled
`Review blocked: insufficient runtime/security context` with the exact unknown
and the conclusion it prevents. Do not invent material assumptions.

Continue independent review areas and report concrete blockers found during
discovery without pretending the affected conclusion is established. Request
durable documentation where future work needs that knowledge, not merely to
record every answer given during review.

## Primary threat and safeguard pass

Identify the small set of most important risks for the review target. Examples:

- data loss or corrupted persisted state
- security boundary bypass
- secret leakage
- command/path/network injection
- panic/crash on normal bad input
- drastic performance or memory regression
- deadlock, task leak, missed cancellation, or unbounded queue growth
- inconsistent state after partial failure
- unsafe/FFI soundness issue

For non-trivial changes, analyze primary risks using:

- asset or invariant
- actor or trigger
- trust boundary crossed
- failure mode
- impact
- safeguard
- evidence/test
- residual risk

For each primary failure scenario, trace what has already happened when failure,
timeout, or cancellation occurs. What state and side effects remain? What does
the caller believe happened? What happens on retry, restart, or concurrent
execution? Identify where cleanup, recovery, and duplicate suppression take
effect. Follow only the branches relevant to the risk, not an exhaustive matrix.

Identify whether each measure prevents, limits, detects, or helps recover from
the failure. Cite concrete evidence and state what it actually establishes:
for example, a type invariant, runtime check, resource bound, targeted test,
benchmark, or operational alert. Do not treat detection as prevention. A test's
existence alone does not establish that it exercises the claimed protection;
inspect how the evidence supports the safeguard and where it falls short.
Prefer evidence that would fail if the safeguard were removed. Mention an unrun
test or command only when its absence qualifies a finding or blocker.

Accepted-risk documentation records a decision; it does not verify a safeguard.
Distinguish existing acceptance from a proposal to accept risk. Before relying on
existing acceptance, verify that it covers the current trigger, impact, and
deployment scope and that its decision-maker had authority for that scope. When
acceptance is needed, present those boundaries and request a decision from the
appropriate authority through the shared contract. Resolve missing scope or
authority before treating acceptance as grounds for making the risk nonblocking.
Do not declare risk accepted merely by documenting it. Preserve stronger
project-specific approval requirements and the polling rule below.

Consider whether targeted verification should be requested, such as:

- negative/adversarial tests for bad input
- fuzz/property tests for parsers, protocol frames, deserialization, path handling, and state machines
- cancellation/fault-injection tests for async or I/O-heavy paths
- regression benchmarks/load tests for drastic performance risks
- Miri, loom, sanitizers, or similar checks where unsafe/concurrency risk justifies them

Do not demand tests for every hypothetical. Demand tests or safeguards for the primary threats that matter for this change.

## Reliability checklist

After the context and primary risks are clear, check:

- **Correctness:** control flow, state transitions, invariants, boundary conditions, empty inputs, maximum sizes, duplicates, ordering, time, and off-by-one cases.
- **Failure modes:** I/O errors, parse errors, invalid config, interrupted operations, partial writes, retries, timeouts, cancellation, cleanup, rollback, and degraded mode.
- **Panics:** production paths should not panic on normal bad input or environmental failure. Audit `unwrap`, `expect`, `panic!`, indexing/slicing, integer overflow/underflow, `todo!`, `unimplemented!`, and `unreachable!`.
- **Error handling:** errors should preserve enough context, use the right abstraction for the layer, and not silently drop important failures.
- **Security:** input validation, auth/authz, path traversal, command injection, deserialization hazards, unsafe file permissions, secret handling, sensitive logs, SSRF-like network access, supply-chain/build-script/proc-macro risks, and new dependency trust boundaries.
- **Trust boundaries:** validate data at the boundary where it crosses from untrusted to trusted. Do not rely on far-away callers to uphold security-critical assumptions.
- **Path/filesystem:** symlinks, TOCTOU, temp files, atomic writes, permissions, cleanup, and path canonicalization when relevant.
- **Concurrency:** races, deadlocks, lock ordering, locks held across `.await`, task lifecycle, cancellation, channel closure, backpressure, shared mutable state, `Send`/`Sync`, atomics ordering, and interior mutability assumptions.
- **Async runtime behavior:** avoid blocking calls in async contexts unless intentionally isolated. Check spawned task errors are observed or intentionally detached.
- **Waiting/wakeup behavior:** reject polling. Use notification-driven wakeups: channels, condition variables, async notifications, file/event watchers, signals, readiness APIs, or runtime timers tied to real deadlines. Polling is acceptable only when the wait depends on an external system that cannot provide a proper notification/wakeup mechanism. Any other rationale is insufficient without explicit user approval and documentation of the approving user's username, bounded cost, backoff or sleeps, cancellation/shutdown handling, and revisit conditions.
- **Rust trait/data invariants:** `Eq`/`Ord`/`Hash`, `Drop`, serialization/deserialization compatibility, and trait invariants should not create surprising or inconsistent behavior.
- **Resource bounds:** memory growth, queue sizes, recursion depth, unbounded reads, large allocations, file descriptor/process leaks, subprocess count, and cleanup on error.
- **Performance cliffs:** algorithmic regressions, hot-path clones/allocation, unnecessary `collect`, blocking work, contention, N+1 patterns, and missing caching only when performance matters for the path.
- **Production readiness:** timeouts, retries, backoff, idempotency, circuit breakers, dependency failure behavior, deploy safety, migration safety, rollback, backup/restore, and recovery path for persisted state.
- **Observability:** important failures should be visible through structured logs, metrics, tracing, actionable alerts, or caller-visible status. Logs must not leak secrets.

## Final primary-doc pass

As the last stage, reflect on what future reliability reviewers and maintainers should learn from this change. Identify reliability knowledge that should be documented for future reviewers and maintainers:

- reliability assumptions
- considered failure modes and why they are acceptable
- known deficiencies or accepted risks
- important trust boundaries
- performance/resource assumptions
- panic/unsafe/concurrency assumptions
- tests, benchmarks, fuzz targets, or safeguards that protect primary threats
- what future changes must update or re-check

Accepted risks should include rationale, impact, scope, acceptance authority, and
revisit triggers. Keep proposed acceptance explicitly unresolved. Future-review
notes should say what kinds of changes must re-check the assumption, test,
benchmark, fuzz target, or safeguard.

Request `SECURITY.md` and same-directory `AGENTS.md` updates when needed under the
ownership and discovery rules above, even when there are no code findings.
Request no update when existing guidance already captures the relevant knowledge.

Request design-decision documentation only for durable major reliability or security choices embodied by the code, such as runtime model, sync/async policy, trust-boundary shape, persistence safety strategy, or concurrency model. Keep accepted-risk details, safeguards, evidence, and revisit triggers in `SECURITY.md`, not in design-decision documentation.

Structurally important code or code with non-trivial reliability aspects should not rely on reviewer memory. Ask the requester to document assumptions and future-review warnings near the relevant code or docs.

## Reporting

Follow the multipart review reporting contract. Report realistic risks, not vague
hypotheticals. For each finding, include its trigger and impact, any needed
documentation update, and the evidence or safeguard needed to cover the fix.
Report context and future-review notes only when they support an actionable
finding, needed decision, or substantive follow-up.

Do not expand the review into a project-wide audit. Report material incidental
reliability problems and separable documentation needs as nonblocking follow-ups
when they do not affect acceptance. Keep acceptance-required corrections and
decisions blocking; do not defer them as follow-ups.
