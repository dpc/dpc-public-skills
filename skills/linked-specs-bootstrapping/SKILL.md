---
name: linked-specs-bootstrapping
description: Adopt Linked Specs in an existing project by surveying its architecture and major components, creating an initial coherent record set, and adding the project instruction. Use when introducing the convention to a project.
user-invocable: true
---

# Bootstrapping Linked Specs

This skill extends `linked-specs` and `linked-specs-updating` with a project-wide migration process. Bootstrapping establishes a useful baseline, not an exhaustive transcription of the repository.

## Survey

Understand the project before creating records:

1. Map the repository structure, major components, packages, services, and ownership boundaries.
2. Inventory existing `specs/` directories, Linked Specs records, and record-ID references before choosing IDs or locations.
3. Read existing architecture, design, requirements, feature, and operational documentation.
4. Inspect the main entry points, public interfaces, dependency direction, data and event flows, persisted state, external integrations, and trust boundaries.
5. Use tests, configuration, schemas, and representative implementation to resolve behavior that documentation leaves unclear.
6. Identify which knowledge is project-wide and which belongs beside a component in a more local `specs/` directory.

Focus on durable knowledge needed to reason about the system. Do not inventory every module or mechanically convert source files and existing documentation.

## Delegation

When delegation is available, prefer assigning each major component's survey and initial local records to a separate agent. Give every agent the shared Linked Specs conventions, its component scope, and known cross-component interfaces.

Keep project-wide architecture and final integration under one coordinating agent. The coordinator reconciles component boundaries, cross-component flows, IDs, links, duplicated knowledge, and conflicting conclusions. Avoid concurrent edits to the same files unless the environment provides safe coordination.

## Initial record set

Create a small, coherent set of records that covers the project's important current shape:

- a project-root `ARCH-<project-name>` overview naming the major components, their responsibilities and relationships, and links to focused records
- component-level `ARCH-*` records where a major component has substantial independently useful architecture
- `DESIGN-*` records for major choices whose rationale or tradeoffs matter to future changes
- `REQ-*` records for known external obligations that constrain the system
- `SPEC-*` records for important cohesive behavior otherwise scattered across code, tests, and documentation

Not every category needs an initial record. Prefer a few meaningful records over speculative, repetitive, or nearly empty files.

Reuse or update existing records where they already serve the intended scope. Detect ID and path collisions, preserve evidence-backed authority, and update references when moving or renaming records. Request clarification before replacing a record whose content or intended authority conflicts with the migration.

Write the current intended system, not its history or an idealized future. Reconcile contradictions among code, tests, and documentation where intent is clear. Request clarification where resolving a contradiction would invent product intent or an architectural choice.

For imported design decisions, derive authority from actual evidence. Existing code without an explicit decision source is `inferred`; migration itself does not make a choice `confirmed`.

Use links to expose important constraints and relationships, but do not create an index or force every record into one connected tree.

## Existing documentation

Determine each existing document's project-defined audience and purpose before changing it. Move durable specification knowledge into Linked Specs when that makes it easier to govern with the relevant code.

Remove or shorten an old document only when its content is represented elsewhere, it no longer serves a distinct purpose, and references can be updated. Preserve human-oriented introductions, tutorials, operations guides, and other documentation that remains useful. Do not add compatibility indexes or migration shims by default.

Do not replace or remove `SECURITY.md`, privacy, compliance, or legal policies, licenses, operational runbooks, or disclosure channels unless maintainers explicitly approve the change and it preserves their non-spec purposes and stable references.

## Sensitive information

Use schemas and sanitized examples when inspecting configuration, state, and operations. Do not read secret stores without an explicit need and authorization. Never reproduce credentials, personal data, private endpoints, or sensitive topology in records or migration tracking; abstract or redact such details and request guidance when the safe visibility is unclear.

## Project instruction

Add the adoption instruction to the project-root `AGENTS.md`, creating the file when necessary:

```md
This project uses the Linked Specs convention; consult the `linked-specs`
skill before working with specs or governed code.
```

Place it with other workspace or documentation guidance. A more local `AGENTS.md` may repeat or refine the instruction only when its scope needs distinct guidance.

## Completion

A bootstrap is complete when:

- the project and every major component have received an architecture pass
- the initial records cover the important architecture, decisions, requirements, and cohesive behavior discovered during those passes
- record placement follows project and component scope
- IDs are repository-unambiguous, headings match filenames, and links resolve
- every pre-existing record and ID reference was retained, safely updated or moved with references fixed, or deleted with explicit approval
- records describe the code consistently, with unresolved intent reported rather than guessed
- records and migration tracking contain no secrets, personal data, or inappropriately exposed sensitive details
- retained documentation still serves a distinct purpose and no removed document remains referenced
- the project-root `AGENTS.md` contains the adoption instruction
- a `linked-specs-review` pass finds no material coverage, drift, authority, scope, or structural problems

For a project too large to cover safely in one change, establish the project overview and the highest-value component records first. Create planning items for the remainder only when authorized and at suitable visibility; otherwise return a proposed backlog. Do not present the bootstrap as complete while scoped work remains or add lifecycle metadata to partial records.
