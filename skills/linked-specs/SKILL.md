---
name: linked-specs
description: Maintain project knowledge as locally scoped, interlinked ARCH, DESIGN, REQ, and SPEC Markdown records with human-readable IDs. Use when creating, updating, discovering, or referencing Linked Specs.
user-invocable: true
---

# Linked Specs

## Purpose

Linked Specs keeps important project knowledge in small, current, interlinked Markdown records. Each record has a human-readable ID, occupies one file, and can be cited from specs, code, tests, reviews, and discussions.

Linked Specs describe the system as it is intended to exist now. They live with the code, evolve with it, and are assumed to agree with it. They are not a historical archive, issue tracker, implementation plan, changelog, or dumping ground for every implementation detail.

When reviewing changes to Linked Specs or checking code against them, load and follow `linked-specs-review`.

## Location and scope

Store records in a `specs/` directory within the directory whose code they govern. Prefer a project-root `specs/` for project-wide records and a package-root `specs/` for package-local records.

More deeply nested or otherwise placed `specs/` directories are allowed when there is a concrete locality or ownership benefit. Avoid centralizing local knowledge merely to keep all records in one directory.

A record's natural scope is the directory containing its `specs/` directory and that directory's descendants. Records may link across scopes when components interact or a local record is constrained by a wider one.

Do not create or maintain index files by default. Discover records using filesystem search, text search, links, and references from code.

## IDs and filenames

Every record uses this filename:

```text
<TYPE>-<short-slug>.md
```

The filename stem is the record ID. Use an uppercase type and a concise lowercase kebab-case slug:

```text
ARCH-runtime.md
DESIGN-async-networking.md
REQ-export-retention.md
SPEC-session-recovery.md
```

`<TYPE>` must be one of `ARCH`, `DESIGN`, `REQ`, or `SPEC`.

An ID should be unambiguous within the repository so it can be found and cited without a path. Before choosing a new ID, search the repository for that stem. Add a component name to the slug when a shorter slug would collide or be unclear.

Avoid cosmetic renames. When a rename is worthwhile, rename the file, update all references, and verify by searching for the old ID. Add `Previously known as: <old-id>` only when that history remains useful.

Do not retain redirect or tombstone files by default. Version-control history preserves deleted and renamed records without adding stale material to agent context.

## Record types

### `ARCH-*`: architecture

Use `ARCH-*` to describe current system or component shape: responsibilities, boundaries, component relationships, dependency direction and layering, ownership and mutation authority, data and event flows, external interfaces, trust boundaries, and architectural invariants.

The default architecture overview for a project or component should be named `ARCH-<project-or-component-name>`. Add focused `ARCH-*` records only when independently referable architectural information has enough substance to justify one.

Architecture records describe what exists and what constraints changes must respect. Put rationale for a deliberate choice in a related `DESIGN-*` record instead of overloading the architecture description.

### `DESIGN-*`: design decisions

Use `DESIGN-*` for major choices that matter to future design or review work. A design record should state the current choice, its rationale, important tradeoffs or alternatives, and how authoritative the choice is.

Use exactly these authority statuses:

- `Status: inferred` — the code embodies this choice, but no explicit decision source was found.
- `Status: unconfirmed` — an agent introduced or changed this choice in the current system without explicit user or maintainer confirmation.
- `Status: confirmed, YYYY-MM-DD, <user-or-id>` — a user or maintainer explicitly approved this choice.

Do not mark an agent-made decision as confirmed. Do not turn accidental or harmful code into a design decision merely because the code currently behaves that way.

A substantive change to a confirmed choice requires fresh approval; until then, set it to `Status: unconfirmed`. Editorial-only corrections do not invalidate confirmation.

Explain enough rationale for a future reviewer to evaluate the decision rather than obey it blindly. Record material downsides, assumptions, rejected alternatives, or circumstances that would justify challenging the choice when they improve future judgment.

### `REQ-*`: external requirements

Use `REQ-*` for externally specified obligations, such as business, product, legal, regulatory, interoperability, or stakeholder requirements.

A requirement should identify what is required, its source or authority, its strength and flexibility, why it exists, consequences of not satisfying it, and relevant constraints, acceptance conditions, or permitted exceptions.

Use clear normative language, but do not present preferences as absolute mandates. Explain the justification well enough that an agent can identify disproportionate cost, contradictions, obsolete assumptions, or a better way to meet the underlying need and push back when warranted.

Internal implementation choices do not become requirements merely because they are important. Record them as architecture, design, or functional specification information as appropriate.

### `SPEC-*`: cohesive functional specifications

Use `SPEC-*` for a cohesive, reasonably complete description of functionality whose behavior is otherwise scattered across code, tests, interfaces, and other documentation.

A functional specification may cover purpose, scope, externally observable behavior, inputs, outputs, state transitions, component interactions, edge cases, failure behavior, invariants, non-goals, and links to governing records.

Describe the functionality holistically without mechanically restating source files or turning the record into an implementation walkthrough.

## Record shape

Start each record with its ID and a concise title:

```md
# SPEC-session-recovery: Session recovery
```

Use plain prose and only as much structure as the subject needs. Recommended metadata is type-specific rather than universal:

```md
# DESIGN-async-networking: Async networking

Status: confirmed, 2026-03-06, maintainer

The networking paths use asynchronous I/O ...

## Rationale

...

Constrained by [REQ-responsive-shutdown](../specs/REQ-responsive-shutdown.md).
```

Prefer Markdown links when linking between records. Include the target ID in the link text so the relationship remains visible in rendered text and searchable in source.

Useful relationship terms include `depends on`, `refines`, `implements`, `constrained by`, and `supersedes`. Use another phrase when more accurate. Do not add relation sections or reciprocal links mechanically. Add links that improve navigation or explain impact.

## Granularity

Create records only for information substantial enough to matter during future implementation, maintenance, or review. Do not atomize every fact or minor choice.

A record should cover one cohesive, independently referable subject. As a rule of thumb, consider splitting a record once it exceeds roughly 200 lines and has clear sub-parts that can stand on their own. Length alone is not a reason to split it.

Prefer a code comment, API documentation, test, or ordinary project documentation when the information is local, mechanically evident, executable, or not important enough to become part of the project specification graph.

## Working with Linked Specs

The presence of a record means it is intended to be current and in sync with the code. Do not add routine lifecycle or implementation-status fields.

Read relevant records before changing what they govern. When code and a record disagree, determine which is wrong and ensure it is corrected in the same change, making only edits you are authorized to make. When intended behavior changes, ensure the code and every affected record are updated; request corrections outside your authority.

An explicit exception applies only when code intentionally or knowingly violates or has not yet reached a current-state record. State the affected area, actual behavior, justification, and intended resolution when known. Never launder accidental drift into an exception. Request clarification rather than guessing an unconfirmed product or architectural choice.

Future proposals belong in planning or issue systems, not current-state records.

References in code and tests should use record IDs where they provide useful rationale or traceability. Do not scatter ceremonial ID comments over self-explanatory implementation.

## Change boundaries

Architectural changes should directly support the change's main goal. An architectural change outside, or unnecessary to, that goal is incidental and may proceed only with explicit user or maintainer approval plus a corresponding `DESIGN-*` record.

When there are strong technical, product, safety, or cost reasons to question a `DESIGN-*` or `REQ-*` record, explain the conflict and proposed alternative rather than silently disregarding or rewriting it.

## Existing documentation conventions

Linked Specs does not assign meaning to `ARCHITECTURE.md`, `design.md`, or similarly named files. Respect their project-defined purpose. If they duplicate Linked Specs, their content may be migrated and the files removed once truly obsolete and unreferenced. Do not create compatibility indexes or migration shims unless requested.
