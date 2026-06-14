---
name: dpc-design-md
description: Maintain compact design.md files that record current major design decisions and their authority status. Use when creating, updating, or reviewing design.md files.
user-invocable: true
---

# design.md

## Purpose

`design.md` is a compact current-state record of major design decisions embodied by the code in the same directory scope. It documents what choice is currently being followed and how authoritative that choice is.

It is not an architecture overview, ADR log, todo list, roadmap, implementation guide, or changelog.

Use `ARCHITECTURE.md` for the current system shape, responsibilities, components, and boundaries. Use `design.md` for major choices behind that shape and their decision status.

## When to create or update

Create or update `design.md` only for decisions that are major enough to matter to future design or review work. Do not create boilerplate files for tiny crates, leaf modules, or obvious local choices.

Good candidates include durable choices about:

- runtime model, sync/async policy, task ownership, or cancellation strategy
- persistence, wire formats, migration strategy, or compatibility policy
- crate boundaries, dependency direction, public API shape, or extension points
- important data ownership, consistency, caching, invalidation, or event-flow rules
- testing strategy, fixture style, or verification approach when it constrains future work
- security, trust-boundary, accepted-risk, or reliability tradeoffs that shape the design

Avoid documenting:

- implementation details better kept in code comments or rustdoc
- the current architecture map, which belongs in `ARCHITECTURE.md`
- rejected alternatives unless mentioning them briefly clarifies the current choice
- open-ended TODOs, roadmap items, or revisit triggers
- every small or obvious choice
- accidental drift that should instead be fixed or reported as a finding

## File header

Every `design.md` should start with this header or an equivalent project-specific variant:

```md
# Design decisions

This file records major design decisions currently embodied by this directory's code, and how authoritative each decision is. It is not an architecture overview, ADR log, todo list, roadmap, implementation guide, or changelog.
```

## Entry format

Use one second-level section per major decision:

```md
## Async IO

Status: inferred

The project uses async I/O for networking paths.

This appears intentional because networking operations need cancellation support and should not block the runtime. Synchronous I/O should be treated as an exception that needs explicit justification.
```

Keep entries compact. Use plain prose by default.

Optional compact fields are allowed when they clarify the current decision:

```md
Alternatives considered: blocking threads, sync API with background workers.

Notes: applies to network-facing runtime paths, not necessarily build scripts or tests.
```

Do not require subsections such as `Decision`, `Rationale`, `Consequences`, or `Alternatives considered` unless the extra structure makes a non-trivial entry easier to read.

## Status values

Use exactly these status forms:

- `Status: inferred` — the code embodies this choice, but no explicit decision source was found.
- `Status: unconfirmed` — an agent introduced, proposed, or changed this choice without explicit user or maintainer confirmation.
- `Status: confirmed, YYYY-MM-DD, <user-or-id>` — a user or maintainer explicitly approved this choice.

Do not mark an agent-made decision as confirmed. If the code suggests a decision that seems accidental, harmful, or inconsistent with project goals, report it as a review finding instead of laundering it into `design.md`.

## AGENTS.md integration

When a `design.md` file exists or is created, the same-directory `AGENTS.md` should tell future agents to read it. Do not dump design decisions into `AGENTS.md`; link to `design.md` instead.
