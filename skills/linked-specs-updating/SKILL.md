---
name: linked-specs-updating
description: Create, update, move, rename, or delete Linked Specs while preserving their scope, authority, links, and agreement with code. Use whenever changing Linked Specs.
user-invocable: true
---

# Updating Linked Specs

This skill extends `linked-specs` with conventions for keeping records concise, current, and useful to future implementation and review.

## Location and scope

Store records in a `specs/` directory within the directory whose code they govern. Prefer a project-root `specs/` for project-wide knowledge and a package-root `specs/` for package-local knowledge. Use deeper or otherwise placed directories only for a concrete locality or ownership benefit.

A record's natural scope is the parent of its `specs/` directory and that parent directory's descendants. Link across scopes when components interact or wider records constrain local ones. Do not centralize local knowledge merely to put all records together.

Do not create index files by default. Records should be discoverable through search, links, and references from code.

## IDs and filenames

Use `<TYPE>-<short-slug>.md`, with an uppercase type and concise lowercase kebab-case slug:

```text
ARCH-runtime.md
DESIGN-async-networking.md
REQ-export-retention.md
SPEC-session-recovery.md
```

`ARCH`, `DESIGN`, `REQ`, and `SPEC` are the standard types. Additional skills may define non-standard record types; when creating or updating one, follow the conventions in the skill that describes it as well as the shared conventions here.

The filename stem is the record ID. It must be unambiguous within the repository, so search before choosing one and add a component name when needed.

Avoid cosmetic renames. For a useful rename, rename the file, update every reference, and search for the old ID. Add `Previously known as: <old-id>` only when that history still matters. Do not retain redirect or tombstone files by default; version-control history is sufficient.

## Record types

The following are the standard record types. See applicable additional skills for any non-standard types.

### `ARCH-*`: architecture

Describe current responsibilities, boundaries, component relationships, dependency direction, ownership, flows, interfaces, trust boundaries, and invariants.

Name the default overview `ARCH-<project-or-component-name>`. Add focused records only for substantial, independently referable subjects. Put rationale for deliberate choices in `DESIGN-*`, not in the architecture description.

### `DESIGN-*`: design decisions

Record a major current choice, its rationale, important tradeoffs or alternatives, and its authority. Use exactly these statuses:

- `Status: inferred` — the code embodies the choice, but no explicit decision source was found.
- `Status: unconfirmed` — the choice lacks explicit human approval.
- `Status: confirmed, YYYY-MM-DD, <human-id[, human-id...]>` — the identified human or humans explicitly approved it.

Only humans can confirm a decision, typically the user requesting the work. An agent's judgment or another agent's approval cannot confirm one. Do not elevate accidental or harmful behavior into a decision. A substantive change to a confirmed choice requires fresh human approval; until then, set its status to `unconfirmed`. Editorial corrections preserve confirmation.

Include enough rationale, downsides, assumptions, and rejected alternatives for future readers to evaluate the choice rather than obey it blindly.

### `REQ-*`: external requirements

Record an external obligation, its source or authority, strength and flexibility, justification, consequences, and relevant constraints, acceptance conditions, or exceptions.

Use clear normative language without presenting preferences as mandates. Explain the underlying need well enough to identify contradictions, obsolete assumptions, disproportionate cost, or better solutions. Internal implementation choices belong in `ARCH-*`, `DESIGN-*`, or `SPEC-*`.

### `SPEC-*`: functional specifications

Describe cohesive functionality whose behavior would otherwise be scattered across code, tests, interfaces, and documentation. Cover relevant behavior, inputs, outputs, state transitions, interactions, edge cases, failures, invariants, and non-goals.

Describe the functionality holistically; do not restate source files or write an implementation walkthrough.

## Record shape and links

Start with the ID and a concise title:

```md
# DESIGN-async-networking: Async networking

Status: confirmed, 2026-03-06, username

The networking paths use asynchronous I/O ...

## Rationale

...

Constrained by [REQ-responsive-shutdown](../specs/REQ-responsive-shutdown.md).
```

Use plain prose and only as much structure as needed. Metadata is type-specific, not universal.

Prefer Markdown links with the target ID as link text. Describe relationships accurately, for example `depends on`, `refines`, `implements`, `constrained by`, or `supersedes`. Add links that improve navigation or explain impact; do not mechanically add relation sections or reciprocal links.

## Content boundaries

Create a record only for durable information substantial enough to affect future implementation, maintenance, or review. Keep one cohesive, independently referable subject per record. Consider splitting a record around 200 lines only when clear sub-parts can stand alone.

Prefer comments, API documentation, tests, or ordinary project documentation for local, mechanically evident, executable, or minor information.

Records describe current state. Do not add routine lifecycle or implementation-status fields, and keep future proposals in planning or issue systems.

When code and a record disagree, determine which is wrong. In the same change, correct every affected artifact you are authorized to edit and request corrections to the others. Request clarification rather than inventing product intent or architectural choices.

Use an explicit exception only for a deliberate, known divergence from a current-state record. State the affected area, actual behavior, justification, and intended resolution when known. Never disguise accidental drift as an exception.

Architectural changes should support the change's main goal. An unnecessary or out-of-scope architectural change requires explicit user or maintainer approval and a corresponding `DESIGN-*` record.

When strong technical, product, safety, or cost reasons undermine a `DESIGN-*` or `REQ-*`, explain the conflict and alternative instead of silently rewriting or disregarding it.

## Existing documentation

Linked Specs gives no special meaning to `ARCHITECTURE.md`, `design.md`, or similar files. Respect their project-defined purpose. Migrate and remove them only when they duplicate Linked Specs and are truly obsolete and unreferenced. Do not create compatibility indexes or migration shims unless requested.
