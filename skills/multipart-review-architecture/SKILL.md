---
name: multipart-review-architecture
description: Use when reviewing a change reasonably likely to alter component boundaries, APIs, ownership, dependency direction, or cross-component data flow, or when explicitly assessing the architecture of existing code.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Some subject overlap with Reliability is intentional. Architecture owns higher-level system shape, integration, placement, and ownership across components; Reliability owns detailed runtime correctness, failure behavior, safety, and resource consequences. Coordinators may narrow these boundaries for a specific review.
---

# Architecture Review

Before starting, read the `multipart-review` skill.

## Goal

Keep the project architecture intentional and consistent by focusing on boundaries, ownership, dependencies, APIs, data flow, and important architectural decisions. Use relevant project documentation as context and report needed semantic updates as findings.

Report concrete architectural consequences, not merely undocumented choices.
Missing documentation warrants action when it leaves a material decision unclear
or omits required durable guidance. Block only when a missing decision could
materially change the review conclusion; ask for clarification through the shared
contract.

## Authority and scope

For documentation implications, cite the path or section when known and describe the semantic delta; provide verbatim text only when wording itself is architecturally important.

Read relevant architecture, design-decision, requirement, and functional-specification documentation when present. Follow the project's documentation conventions. Do not focus on local style, formatting, routine implementation details, test coverage, or reliability except when they reveal an architectural issue.

Judgment owns whether the approach is warranted and whether better alternatives
exist. Architecture owns its boundaries, responsibility placement, dependencies,
and integration. If architectural analysis exposes a broken premise, send the
evidence to the coordinating reviewer—or the requester when reviewing directly—
rather than treating the approach as fixed or repeating the alternatives review.

Architecture checks where obligations live and whether the structure gives their
owners the means to uphold them. Reliability checks whether actual runtime paths
uphold them under failures, races, retries, and resource pressure. Route those
implementation concerns through the shared contract rather than investigating
them twice.

## Review workflow

1. Identify the review target, stated main goal, affected packages and consumers, changed public APIs, data formats, persistence, protocols, and state. Include approval or decision-authority information only when project conventions require it.
2. Read applicable `AGENTS.md` files.
3. Discover and read only the project documentation relevant to architectural judgment.
4. Read nearby README files, ADRs, RFCs, focused design documents, and relevant source only as needed to validate the specs and architecture.
5. Establish the relevant before/after structure: which responsibilities, dependencies, state owners, interfaces, or execution boundaries move or appear? Distinguish changes within an existing boundary from changes to the boundary itself.
6. Use that structural difference to select deeper checks against the governing constraints and intended change. For an existing-code assessment, use the selected area's responsibilities and boundaries instead.
7. Report actionable architecture findings and needed project-documentation updates.

Affected areas include direct changes and downstream consumers when public APIs, persisted data, wire formats, protocols, events, or shared state change.

## Data architecture deep dive

Trace state whose ownership, representation, propagation, lifetime, or consistency
obligations change, plus the dependencies needed to assess those changes. For an
existing-code assessment, focus on important state within the selected area.
Identify:

- canonical source of truth
- owning component, package, type, process, or external system
- who may mutate it and through which API
- who may observe it
- update propagation: direct calls, events, channels, databases, caches, filesystems, protocols, or replay
- consistency model: immediate, transactional, eventual, best-effort, cached, stale, or manually reconciled
- ownership and contracts for invalidation, retries, deduplication, replay, and conflict handling
- ownership and coordination of startup, shutdown, recovery, migration, and versioning
- whether the language's type system encodes ownership and invariants instead of hiding them behind globals, broad locks or shared references, loosely typed maps, or bags of fields

For non-trivial data architecture, a compact table may help:

| Data/state | Owner/source of truth | Mutators | Observers | Propagation | Consistency/invalidation |
| --- | --- | --- | --- | --- | --- |

## Architectural review checklist

For each materially changed boundary—or each material boundary selected in an
existing-code assessment—identify what each side owns, what it may assume, and
what it must guarantee. Check whether the interface gives the
responsible component enough information and control to uphold its obligations.
Flag responsibilities split across components without a clear coordinating owner.

Using relevant governing constraints and the structural analysis, check:

- **Architecture violations:** Does the change violate documented layering, ownership, routing, persistence, or extension boundaries?
- **Unintentional drift:** Does it work locally while eroding the intended system shape?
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
- **State and events:** Do transitions, ordering, replay, caches, invalidation, and consistency obligations have clear owners and compatible contracts?
- **External boundaries:** Are filesystem, network, UI, extension, database, subprocess, and FFI boundaries explicit and correctly owned?
- **Configuration:** Are policy knobs, defaults, and failure behavior owned and specified by the appropriate layer?
- **Features/dependencies:** Do feature flags and dependencies preserve layering?
- **Migration and rollout:** When the deployment model requires staged change, which component versions or data representations may coexist, who owns conversion, and when can the old path be removed? Check rollback obligations where required. Do not invent backward-compatibility or rolling-upgrade requirements the project does not have.

## Pitfalls and non-goals

- Do not bless accidental architecture by updating records to match code.
- Do not create boilerplate specs or split architectural knowledge into excessive records.
- If documentation and code disagree architecturally, report the discrepancy and the intended outcome when established. Otherwise ask for a decision rather than inventing the resolution.

## Reporting

Follow the multipart review reporting contract. For each finding, identify the
concrete consequence and supporting governing constraint or evidence of a
responsibility, dependency, or integration problem. State whether the issue is
introduced, worsened, or pre-existing.
Route substantive nonblocking architecture gaps through the common contract's
follow-up mechanism; otherwise omit them. Do not summarize the current
architecture unless needed as evidence.
