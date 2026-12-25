---
name: multipart-review-reliability
description: Use to review a change/code which may materially changes non-trivial production behavior, trust boundaries, failure handling, concurrency, resource use, persistence, or when explicitly assessing those risks in existing code.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Some subject overlap with Architecture is intentional. Reliability owns runtime correctness and failure consequences; Architecture owns system shape, integration, placement, and ownership across components. The triage reviewer may narrow these boundaries for a specific review.
  Security is one source of runtime risk, not a mandatory threat-modeling or SECURITY.md workflow for every change. Documentation follows project conventions and the knowledge future maintainers need.
---

# Reliability Review

Read the `multipart-review-common` skill.

## Goal and scope

Check whether the code behaves correctly under realistic inputs, failures,
concurrent execution, and resource pressure. Focus on the few risks that matter
for the change or selected code area.

Reliability owns runtime correctness, recovery, performance cliffs, and resource
bounds, including concrete security and memory-safety failures. Architecture owns
where responsibilities belong and whether interfaces support them.
Maintainability owns whether tests and explanations remain understandable.

## Review workflow

1. Identify affected entry points, callers, state, side effects, and tests.
2. Read applicable `AGENTS.md` files and the project documentation relevant to the
   affected behavior. Establish the runtime context needed to judge it.
3. Select the primary failure scenarios and trace partial progress and recovery.
4. Inspect the implementation and evidence for the protections it relies on.
5. Report concrete findings and missing documentation that future maintainers
   need.

## Runtime context

Establish the facts that could change the conclusion: how and where the code runs,
who supplies its inputs, configuration, external dependencies, concurrency model,
expected scale, and compatibility or persisted-state requirements. Investigate
permissions and sensitive data when the affected path uses them.

Use relevant documentation, source, and configuration. If a material fact remains
unknown, ask the exact question through the shared review contract and report a
`blocker` explaining which conclusion it prevents. Continue independent areas.
For minor uncertainty, state the limited assumption and proceed.

## Failure scenarios and evidence

For each primary risk, identify the trigger, invariant at risk, and impact.
Trace what has happened when an error, timeout, or cancellation occurs:
what state and side effects remain, what the caller believes happened, and what
retry, restart, or concurrent execution does next. Check cleanup, recovery, and
duplicate suppression along the relevant paths.

Inspect the protection and the evidence supporting it: a type invariant, runtime
check, resource bound, targeted test, benchmark, or operational signal. Establish
whether it prevents, limits, detects, or helps recover from the failure. Detection
does not prevent failure, and a test's name or existence does not establish
coverage. Prefer evidence that would fail without the protection.

Request targeted verification where evidence is missing for a concrete risk:
fault-injection or cancellation tests for partial progress, property tests or
fuzzing for parsers and state machines, load tests for performance cliffs, or
memory/concurrency tools for unsafe code and synchronization. Mention unrun
checks only when that absence qualifies a finding.

Treat risk acceptance as a decision, not evidence that a protection works. Check
that existing acceptance covers the current trigger, impact, and deployment scope.
Request any needed decision under the project's approval rules; recording a risk
does not constitute acceptance.

## Reliability checks

Select checks relevant to the primary risks:

- **Correctness:** control flow, state transitions, invariants, empty and maximum
  inputs, duplicates, ordering, time, and boundary conditions. Check trait and
  data contracts such as `Eq`/`Ord`/`Hash`, `Drop`, and serialization compatibility.
- **Implicit state machines:** look for lifecycle states encoded across flags,
  optional fields, callbacks, or call ordering. Reconstruct the valid states and
  transitions; check for invalid combinations, missing or repeated transitions,
  and stale state after errors, cancellation, retries, or concurrent events.
  First look for unnecessary state to remove or derive from one source of truth.
  For the remaining state, prefer explicit states and transitions in the code,
  such as a state enum and checked transitions. Tie findings to a concrete
  failure or an invariant the representation fails to enforce.
- **Failure handling:** I/O and parse errors, invalid configuration, partial
  writes, retries, timeouts, cancellation, cleanup, rollback, and degraded modes.
  Errors should preserve useful context and reach the caller or operator.
- **Panics and memory safety:** normal bad input and environmental failures
  should not panic production paths. Inspect unchecked access, arithmetic,
  assertions, and placeholders. Check unsafe and FFI invariants where touched.
- **Concurrency:** races, deadlocks, lock ordering, shared state, atomic ordering,
  and task/channel lifecycles. In async paths, check blocking work, locks held
  across suspension, cancellation, and whether spawned task failures are observed
  or intentionally detached.
- **Waiting and wakeups:** reject polling. Use notifications, readiness APIs,
  synchronization primitives, or timers tied to real deadlines. Polling is
  acceptable only when an external system cannot provide a proper wake-up mechanism.
  Any other rationale requires explicit user approval and documentation of the
  approving user's username, bounded cost, backoff or sleeps, cancellation and
  shutdown handling, and revisit conditions.
- **Resource use:** bound memory, queues, recursion, reads, allocations, file
  descriptors, and subprocesses. Check cleanup on error and performance cliffs
  from algorithm changes, contention, repeated work, and hot-path allocations.
- **Persistence and operations:** atomic writes, filesystem races, compatibility,
  migrations, deployment, rollback, backup/restore, and recovery after restart.
  Check dependency failures, retry limits, backoff, idempotency, and actionable
  failure reporting.
- **Security:** when inputs or access cross a relevant boundary, check validation,
  authorization, injection, permissions, and exposure of sensitive data, including
  logs. Tie findings to a reachable path and concrete impact in the supported
  deployment.

## Documentation

Request documentation for non-obvious assumptions, failure behavior, resource
limits, and recovery requirements that future changes must preserve. Include
known deficiencies, accepted risks and their rationale, scope, decision-maker,
and revisit conditions when relevant. Identify which changes must recheck the
assumption or its supporting evidence.

Use the project's existing documentation conventions and link rather than
duplicate information. Put local invariants near the code, durable design choices
in design documentation, and relevant security assumptions in security
documentation. Name the path or section to update and the knowledge to add or
correct, rather than requesting a standard set of new documents. Leave accurate
guidance unchanged.

## Reporting

Follow the multipart review reporting contract. For each finding, state the
trigger, impact, and evidence or protection needed to address it, including any
necessary documentation update. Report missing context only when it prevents a
conclusion or requires a decision.

Keep acceptance-required corrections and decisions blocking. Report incidental
problems and separable documentation needs as nonblocking follow-ups rather than
expanding the review into a project-wide audit.
