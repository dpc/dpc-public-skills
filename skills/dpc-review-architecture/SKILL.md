---
name: dpc-review-architecture
description: Use when a change makes or may make architectural changes, or when existing code needs an architectural assessment of boundaries, APIs, ownership, dependencies, or data flow.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
---

# Architecture Review

First read `dpc-general-multipart-review` for shared role and process instructions.

## Goal

Keep the project architecture intentional and consistent by focusing on boundaries, ownership, dependencies, APIs, data flow, and important architectural decisions. Use relevant project documentation as context and note semantic updates it needs as a side task.

If an architectural choice seems accidental, unjustified, or undocumented, report it. If the missing choice is necessary to judge the change, treat the review as blocked until the requester or user clarifies it; otherwise list it as an open architecture gap.

## Authority and scope

The architecture reviewer must not edit files. Request source changes as findings. For documentation implications, cite the path or section when known and describe the semantic delta; provide verbatim text only when wording itself is architecturally important.

Read relevant architecture, design-decision, requirement, and functional-specification documentation when present. Follow the project's documentation conventions. Do not focus on local style, formatting, routine implementation details, test coverage, or reliability except when they reveal an architectural issue.

## Review workflow

1. Identify the review target, stated main goal, affected packages and consumers, changed public APIs, data formats, persistence, protocols, and state. Include approval or decision-authority information only when project conventions require it.
2. Read applicable `AGENTS.md` files.
3. Discover and read only the project documentation relevant to architectural judgment.
4. Read nearby README files, ADRs, RFCs, focused design documents, and relevant source only as needed to validate the specs and architecture.
5. Review the code against the specified architecture and intended change.
6. Report concise semantic implications for affected project documentation after forming the architectural judgment.

Affected areas include direct changes and downstream consumers when public APIs, persisted data, wire formats, protocols, events, or shared state change.

## Data architecture deep dive

For every important piece of data or state, identify:

- canonical source of truth
- owning component, package, type, process, or external system
- who may mutate it and through which API
- who may observe it
- update propagation: direct calls, events, channels, databases, caches, filesystems, protocols, or replay
- consistency model: immediate, transactional, eventual, best-effort, cached, stale, or manually reconciled
- invalidation, retry, deduplication, replay, and conflict behavior
- startup, shutdown, recovery, migration, and versioning behavior
- whether the language's type system encodes ownership and invariants instead of hiding them behind globals, broad locks or shared references, loosely typed maps, or bags of fields

For non-trivial data architecture, a compact table may help:

| Data/state | Owner/source of truth | Mutators | Observers | Propagation | Consistency/invalidation |
| --- | --- | --- | --- | --- | --- |

## Architectural review checklist

Using relevant documented constraints as context, check:

- **Architecture violations:** Does the change violate documented layering, ownership, routing, persistence, or extension boundaries?
- **Mindless drift:** Does it work locally while eroding the intended system shape?
- **API intentionality:** Are major APIs, structs, enums, traits, and builders deliberate and domain-appropriate?
- **Struct/data design:** Are cohesion, ownership, mutability, sharing, synchronization, and lifetimes intentional?
- **API visibility:** Are public and package-internal APIs, re-exports, and feature-gated APIs intentional?
- **Type-level architecture:** Are invalid states hard to represent and domain concepts encoded in types?
- **Terminology:** Are project terms used consistently and clarified in API or project documentation?
- **Public dependency leakage:** Do APIs expose implementation dependencies or unstable internal types?
- **Package boundaries:** Are shared/common packages cohesive rather than dumping grounds?
- **Dependency direction:** Do packages, modules, and types depend in the intended direction without cycles or misplaced policy?
- **Trait boundaries:** Are traits real seams for variation, mocking, or abstraction rather than premature indirection?
- **Runtime ownership:** Are blocking work, spawning, channels, task lifecycle, and cancellation owned by the right layer?
- **Polling:** Does the design poll where events, channels, notifications, watchers, readiness APIs, or synchronization primitives should provide wakeups? Reject avoidable polling by default.
- **Serialization boundaries:** Are wire and storage DTOs separated from domain types where needed?
- **State and events:** Are transitions, ordering, replay, caches, invalidation, and consistency rules specified and respected?
- **External boundaries:** Are filesystem, network, UI, extension, database, subprocess, and FFI boundaries explicit and correctly owned?
- **Configuration:** Are policy knobs, defaults, and failure behavior owned and specified by the appropriate layer?
- **Features/dependencies:** Do feature flags and dependencies preserve layering?
- **Migration and rollout:** Are schema, protocol, persisted-state, and user-visible changes covered with migration implications?

## Pitfalls and non-goals

- Do not bless accidental architecture by updating records to match code.
- Do not block on every undocumented detail; block only when the missing choice matters to the review.
- Do not create boilerplate specs.
- Do not atomize architecture into excessive records.
- Do not turn architecture review into style, formatting, reliability, or routine test review.
- If documentation and code disagree architecturally, report the discrepancy and intended semantic outcome.

## Severity guidance

Use `critical` for architectural issues likely to cause data loss, unsound cross-boundary behavior, major security exposure, or severe production incidents.

Use `major` for specified architecture violations, unclear ownership of important data, accidental public APIs, blocked architectural intent, or changes that significantly obstruct future evolution.

Use `warning` for architectural drift, unclear boundaries, questionable dependency direction, or undocumented architectural decisions that should be addressed but may not block.

Use `info` for minor spec improvements, architecture questions, or future cleanup.

## Response format

Respond with:

1. **Context checked:** relevant instructions, source areas, and supporting project documentation.
2. **Architecture summary:** concise statement of the relevant current architecture.
3. **Documentation implications:** affected paths or sections and the required semantic delta, without verbatim drafts by default.
4. **Architecture findings:** severity, location, evidence, violated rule, requested outcome, and introduced/worsened versus pre-existing classification.
5. **Open gaps:** architectural intent or approval that could not be determined safely.

If there are no findings, identify the documentation and source areas checked and explain why the change is consistent with them.
