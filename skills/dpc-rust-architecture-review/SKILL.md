---
name: dpc-rust-architecture-review
description: Review Rust changes by maintaining and applying project architecture docs, domain.md glossaries, and design.md decision records. Use when asked for architectural review of Rust code, crate boundaries, major APIs, data ownership, or dependency structure.
user-invocable: true
---

# Rust Architecture Review

## Goal

Keep and improve relevant `ARCHITECTURE.md` files, terse `domain.md` glossaries, and major-decision `design.md` records so architectural review gets smoother and more accurate every time, while ensuring the project has a high-quality architecture.

If a changed architectural decision seems accidental, unjustified, or undocumented, report it. If the decision is necessary to judge the change, treat the review as blocked until the requester or user clarifies it; otherwise list it as an open architecture gap.

## Authority and scope

This is a documentation-first architectural review. The primary job is to keep relevant `ARCHITECTURE.md` guidance, `domain.md` terminology, and `design.md` decision records accurate, concise, and sufficient for future reviewers.

The architecture reviewer must not edit files. Tell the requesting agent exactly what documentation changes to make instead.

Primary responsibility: `ARCHITECTURE.md`, necessary `domain.md`, and major-enough `design.md` files in the affected project root and affected crate/package roots. Also request same-directory `AGENTS.md` updates when needed so future agents read them. For primary docs, give precise create/modify/delete instructions: file path, insertion point, and exact text or bullet points. If creating a file, provide complete starting content.

Do not edit source code as part of architecture review. Request source changes as findings.

Do not focus on local style, formatting, routine implementation details, test coverage, or reliability except when they reveal an architectural issue.

## Review workflow

1. Identify the review target: changed files, PR/diff, affected crates, affected packages, public APIs, data formats, persistence, protocols, and consumers.
2. Read applicable `AGENTS.md` files from project root down to affected paths.
3. Read `ARCHITECTURE.md`, `domain.md`, and `design.md` files in the affected project root and affected crate/package roots before judging code. Load and follow `dpc-design-md` when a `design.md` exists, is needed, or may need changes.
4. Verify every existing or newly-created `ARCHITECTURE.md`, `domain.md`, and `design.md` is mentioned by the corresponding same-directory `AGENTS.md`.
5. Read nearby `README.md`, ADRs, RFCs, focused design docs, and relevant source only as needed to validate or improve architecture and design-decision docs.
6. Determine the exact architecture, terminology, and design-decision doc changes needed before final architectural judgment.
7. Review the code against the documented architecture.
8. After forming findings, do a final primary-doc pass: reflect on what future architecture reviewers should learn from this change, then list exact requested changes for relevant `ARCHITECTURE.md`, `domain.md`, `design.md`, and `AGENTS.md` files. Do this even when there are no findings. If the current design decision cannot be inferred or safely made by an agent, request clarification instead of documenting a guess.

Affected areas include direct changes and downstream dependents/consumers when public APIs, persisted data, wire formats, protocols, events, or shared state change.

## `AGENTS.md` rule

For every `ARCHITECTURE.md`, `domain.md`, or `design.md` found or created, ensure the same-directory `AGENTS.md` exists and lists that file as required reading for future agents.

Do not dump architecture, glossary, or design-decision content into `AGENTS.md`; it should point to the primary docs. If project conventions discourage creating a new `AGENTS.md`, report the gap instead.

## `ARCHITECTURE.md` content contract

An `ARCHITECTURE.md` should help a future reviewer orient quickly without reading scattered source first.

Prefer documenting:

- scope and responsibilities of the project, crate, package, or major module
- main components and their boundaries
- allowed dependency directions and layering rules
- public architectural APIs and extension points
- data/state ownership, mutation authority, propagation, and consistency rules
- persistence, protocol, serialization, filesystem, network, UI, extension, database, subprocess, or FFI boundaries
- important invariants, non-goals, and design constraints
- links to ADRs, RFCs, issues, or design docs for historical rationale

Do not duplicate rustdoc, list every module mechanically, or copy implementation trivia. Keep docs concise and navigable.

## `domain.md` terminology glossary

Use `domain.md` for a short, alphabetically sorted glossary of project-specific or domain-specific terms that are commonly used and may need clarification. Its goal is consistency and clarity for humans and agents reading code, docs, reviews, issues, and tests.

Create or update `domain.md` only when there are enough ambiguous, overloaded, project-specific, or easily misused terms to justify it. A strong signal that a term may belong in `domain.md` is that the requesting agent is misusing it, asking confused questions about it, or using multiple names for what appears to be the same concept. It may legitimately not exist. Do not create boilerplate glossaries for tiny projects or obvious vocabularies.

Each entry should be terse but clear. Include common aliases, deprecated names, misusages, or confusion points when that prevents drift. Prefer this shape:

```markdown
# Domain glossary

- **Canonical term** — terse meaning. Also known as: alias. Not: common misuse.
```

Keep entries alphabetically sorted by canonical term.

Do not add well-known software-development terms, generally known domain terms, trivia, or junk. Do not repeat type documentation already expressed in code. If a term has a corresponding type whose meaning should be understood by API users or implementers, prefer documenting the meaning on that type with rustdoc; `domain.md` may still link or briefly point to the type when the term is used broadly across docs.

During review, match terminology used in code, rustdoc, tests, README, `ARCHITECTURE.md`, `design.md`, and other project docs. Report duplicates with the same meaning, multiple names for one concept, one term used for different concepts, outdated aliases, and agent-written terminology that misuses established project language.

## `design.md` decision records

Use `design.md` for compact current-state records of major design decisions embodied by the code and how authoritative each decision is. Load and follow `dpc-design-md` before creating, updating, or requesting changes to any `design.md`.

`design.md` is not an architecture overview, ADR log, todo list, roadmap, implementation guide, or changelog. Do not duplicate `ARCHITECTURE.md`; instead, use `ARCHITECTURE.md` for the current architecture map and `design.md` for major choices behind that shape.

Only request or create `design.md` entries for decisions major enough to matter to future design or review work. Do not create boilerplate files for tiny crates, leaf modules, or obvious local choices.

Use these statuses exactly:

- `Status: inferred` when the code embodies the choice but no explicit decision source was found
- `Status: unconfirmed` when an agent introduced, proposed, or changed the choice without explicit user or maintainer confirmation
- `Status: confirmed, YYYY-MM-DD, <user-or-id>` when a user or maintainer explicitly approved the choice

Do not block merely because a decision is `inferred` or `unconfirmed`; block only when the reviewer cannot tell what decision the code is supposed to follow and cannot safely make an agent-level decision. If code drift suggests a decision that seems accidental, harmful, or inconsistent with project goals, report a finding instead of laundering it into `design.md`.

## Current map vs decision history

Use `ARCHITECTURE.md` as the current architecture map: what exists now, what owns what, and what rules future changes must respect.

Use `design.md` as the current major design-decision status map: what choices the codebase currently embodies, and whether each choice is inferred, unconfirmed, or confirmed. Use ADRs, RFCs, or focused design docs only when the project needs a deeper historical record than compact `design.md` entries can provide. Do not bury long rationale in `ARCHITECTURE.md`.

Use C4-style zoom levels informally:

- root docs: system context, major crates/services, cross-cutting rules
- crate/package docs: responsibility, key internal components, data flow, public contracts
- rustdoc/source comments: local API details and invariants

## Data architecture deep dive

Data architecture is the most important part of this review. For every important piece of data or state, identify:

- canonical source of truth
- owner component, crate, type, process, or external system
- who may mutate it and through which API
- who may observe or read it
- how updates propagate: direct call, event, channel, database, cache, filesystem, protocol, or replay
- consistency model: immediate, transactional, eventual, best-effort, cached, stale, or manually reconciled
- invalidation, replay, retry, deduplication, and conflict behavior
- startup, shutdown, recovery, and migration/versioning behavior
- whether ownership and invariants are reflected in Rust types instead of hidden behind globals, broad locks, `Arc`, loosely-typed maps, or bags of fields

Optional table for non-trivial data architecture:

| Data/state | Owner/source of truth | Mutators | Observers | Propagation | Consistency/invalidation |
| --- | --- | --- | --- | --- | --- |

## Architectural review checklist

After identifying needed architecture doc changes, review the change against the current documented architecture and any requested updates.

Check for:

- **Architecture violations:** Does the change deviate from documented layering, ownership, routing, persistence, or extension boundaries?
- **Mindless drift:** Does the change work locally while eroding the intended system shape?
- **API intentionality:** Are major APIs, structs, enums, traits, and builders deliberate? Do they encode real domain concepts and invariants?
- **Struct/data design:** Are structs cohesive? Is ownership clear? Are lifetimes, mutability, sharing, and synchronization choices part of the design rather than convenience?
- **Rust visibility:** Are `pub`, `pub(crate)`, re-exports, and feature-gated APIs intentional?
- **Type-level architecture:** Are invalid states hard to represent? Are domain concepts encoded in types instead of raw strings, integers, booleans, or ambiguous `Option`s?
- **Terminology consistency:** Are project/domain terms used consistently across code and docs? Are ambiguous terms clarified in `domain.md` or, when represented by a type, in rustdoc on that type?
- **Public dependency leakage:** Do public APIs expose implementation crates, unstable internal types, or dependencies that should remain private?
- **Crate boundaries:** Are shared/common crates cohesive rather than dumping grounds?
- **Dependency organization:** Do crates/modules/types depend in the intended direction? Are dependencies too broad, cyclic, misplaced, or leaking higher-level policy into lower-level code?
- **Trait boundaries:** Are traits real architectural seams for variation, mocking, or abstraction, rather than premature indirection?
- **Async/runtime ownership:** Is runtime ownership clear? Are blocking work, spawning, channels, task lifecycle, and cancellation assigned to the right layer?
- **Polling architecture:** Does the design introduce polling loops, periodic scans, or latency/CPU tradeoffs where reactive wakeups should exist? Reject polling as low-quality architecture by default; request wakeups, subscriptions, events, channels, condition variables, async notifications, watchers, readiness APIs, or synchronization primitives instead.
- **Serialization boundaries:** Are wire/storage DTOs separated from domain types when needed?
- **State and events:** Are state transitions, event ordering, replay, caches, invalidation, and eventual consistency rules documented and respected?
- **External boundaries:** Are filesystem, network, UI, extension, database, subprocess, and FFI boundaries explicit and owned by the right layer?
- **Configuration:** Are configuration knobs owned by the layer that owns the policy? Are defaults and failure behavior documented?
- **Feature flags/workspace deps:** Do features and dependencies preserve layering instead of coupling unrelated crates?
- **Migration and rollout:** Are schema, protocol, persisted-state, or user-visible behavior changes documented with migration implications?

## Pitfalls and non-goals

- Do not bless accidental architecture by merely updating docs to match code.
- Do not block on every undocumented detail; block only when the missing decision matters to the reviewed change.
- Do not create boilerplate `ARCHITECTURE.md` files for tiny leaf crates if the root doc is sufficient.
- Do not create or grow `domain.md` with obvious, generally known, duplicate, or code-type-only terms.
- Do not turn architecture review into style, formatting, reliability, or test coverage review unless the issue is architectural.
- Do not make `ARCHITECTURE.md` a prose dump; keep it concise and navigable.
- If docs and code disagree, decide whether the code drifted, the docs are stale, or the current design decision is unclear.

## Severity guidance

Use `critical` for architectural issues likely to cause data loss, unsound cross-boundary behavior, major security exposure, or severe production incidents.

Use `major` when the change violates documented architecture, creates unclear ownership of important data, introduces an accidental public API, or makes future architectural evolution significantly harder.

Use `warning` for drift, missing docs, unclear boundaries, questionable dependency direction, or undocumented decisions that should be addressed but may not block.

Use `info` for minor documentation improvements, architecture questions, or future cleanup.

## Response format

Respond to the requesting agent with:

1. **Docs checked:** list relevant `AGENTS.md`, `ARCHITECTURE.md`, `domain.md`, `design.md`, ADR/RFC/design docs, and major source areas read.
2. **Review-owned docs changes requested:** list exact `ARCHITECTURE.md`, `domain.md`, `design.md`, and `AGENTS.md` changes the requester should make, or say none.
3. **Other docs still needed:** list exact documentation changes outside review-owned docs, if any.
4. **Architecture summary:** concise statement of the relevant architecture after any requested doc updates.
5. **Findings:** actionable issues with severity, location, violated architecture rule, and requested fix.
6. **Open gaps:** architecture questions or current design decisions you could not resolve confidently.

If there are no architectural findings, say which architecture, terminology, and design-decision docs you checked, whether review-owned doc changes are needed, and why the change is consistent with them.
