---
name: linked-specs-updating
description: Use whenever creating, modifying, moving, renaming, or deleting Linked Specs records.
user-invocable: true
---

# Updating Linked Specs

This skill extends `linked-specs` with conventions for keeping records concise, current, and useful to future implementation and review.

## Location and scope

Store records in a `specs/` directory within the directory whose code they govern. Prefer a project-root `specs/` for project-wide knowledge and a package-root `specs/` for package-local knowledge. Use deeper or otherwise placed directories only for a concrete locality or ownership benefit.

A record's natural scope is the parent of its `specs/` directory and that parent directory's descendants. Link across scopes when components interact or wider records constrain local ones. Do not centralize local knowledge merely to put all records together.

Do not create index files. Records should be discoverable through search, links, and references from code.

## IDs and filenames

Use `<TYPE>-<short-slug>.md`, with an uppercase type and concise lowercase kebab-case slug:

```text
ARCH-runtime.md
GATE-nonblocking-network-operations.md
REQ-export-retention.md
SPEC-session-recovery.md
```

`ARCH`, `GATE`, `REQ`, and `SPEC` are the standard types. For a non-standard type, follow the applicable additional skill as well as the shared conventions here.

The filename stem is the record ID. It must be unambiguous within the repository, so search before choosing one and add a component name when needed.

Avoid cosmetic renames. For a useful rename, rename the file, update every reference, and search for the old ID. Add `Previously known as: <old-id>` only when that history still matters. Do not retain redirect or tombstone files by default; version-control history is sufficient.

## Record types

### `ARCH-*`: architecture

Describe current responsibilities, boundaries, component relationships, dependency direction, ownership, flows, interfaces, trust boundaries, and invariants.

Name the default overview `ARCH-<project-or-component-name>`. Keep it focused on the most important high-level topology so readers can orient quickly; it is not an inventory of implementation details. Add focused records only for substantial, independently referable component or subsystem architecture that readers can load when needed. Keep ordinary rationale in the appropriate local documentation. Use `GATE-*` only when the user explicitly requests a barrier against agent-initiated change.

### `GATE-*`: user-requested change gates

Preserve the smallest statement of a major governing constraint that agents must not change or reverse without returning to the user. A qualifying constraint affects future work, could reasonably be changed, and is important enough that agent-initiated reversal must be blocked. A gate states what is fixed and what the user is trying to accomplish; it does not describe how the constraint is implemented or managed.

Start its substantive content with `## Gate`. State the governing constraint directly and explicitly prohibit agents from changing or reversing it unless the user explicitly requests changing that gate. Follow it with `## Justification`, explaining what the user is trying to accomplish with the gate. Include only the context needed to recognize whether future work conflicts with that purpose.

Record the request that explicitly established the gate:

- `Requested: YYYY-MM-DD, <user-id[, user-id...]>`

Every gate requires a user request that explicitly asks to establish that gate and states its exact constraint. Keep candidates, inferred constraints, prospective choices, options still being evaluated, and recommendations in the planning system or an appropriate non-gate record.

Do not create a `GATE-*` merely because code changed. It is not a design or decision record, an implementation description, a change summary, an implementation plan, or a post-hoc justification for a routine choice. Components, APIs, data flow, realization details, consequences, rollout, migration, testing, task breakdowns, sequencing, and progress belong in their appropriate local documentation or planning system. An implementation plan may cite a gate as a governing constraint, but must not be stored in the gate record.

Create a new `GATE-*` only when the user explicitly asks to establish or document a gate, including for an existing constraint. A request for implementation, documentation, research, planning, recommendations, or normal task work is not such a request. Neither the user's selection among options nor acceptance of a plan or other work establishes a gate. The constraint must still be important beyond the implementing change, and the record must remain useful independently of it. An explicit gate request does not make a minor choice major; use comments, tests, API documentation, or ordinary project documentation for minor choices.

Only an explicit user request mentioning the gate can establish or change its exact constraint. An agent's judgment, another agent's request, implementation behavior, or an implicit consequence of other work cannot establish or change one. Do not elevate accidental or harmful behavior into a gate.

Do not edit a gate to describe a proposed replacement. Keep the recorded constraint until the user explicitly requests changing that gate and states the exact replacement; then record the new request metadata. Implementation drift never authorizes synchronizing a gate. When implementation diverges, escalate instead of changing the record. Even editorial corrections require an explicit user request mentioning the gate.

When a gate record accompanies implementation, documentation, or other work, keep it in that work's change and review scope. Do not split it into a separate change for review, and do not start or delegate a separate agent review for it. Only the user reviews a gate record separately, when the user explicitly chooses to do so.

### `REQ-*`: external requirements

Record an external obligation, its source or authority, strength and flexibility, justification, consequences, and relevant constraints, acceptance conditions, or exceptions.

Use clear normative language without presenting preferences as mandates. Explain the underlying need well enough to identify contradictions, obsolete assumptions, disproportionate cost, or better solutions. Internal implementation choices belong in appropriate local documentation or, when they meet the record thresholds, `ARCH-*` or `SPEC-*`.

### `SPEC-*`: functional specifications

Create a functional specification only for a non-local behavioral contract whose implementation is necessarily distributed and which no single implementation artifact can own coherently. When the implementation is reasonably localized, keep its documentation beside it instead.

Every `SPEC-*` must include a `## Record justification` section after any `## Status` section and before the functional description. In one sentence, identify the distributed implementation areas and explain why none is a coherent local owner. If that cannot be stated honestly and concretely in one sentence, do not create the record; do not manufacture a justification to retain a desired document.

State only the non-local contract and invariants that the identified local artifacts cannot own. Omit behavior already clear from APIs, types, tests, CLI help, configuration documentation, or nearby comments. Do not restate source files or write an implementation walkthrough.

`SPEC-*` records must not contain source code or implementation excerpts.
Refer to code only by stable identifiers, such as module, type, function,
command, or configuration-key names.

## Record shape and links

Start with the ID and a concise title:

```md
# GATE-nonblocking-network-operations: Nonblocking network operations

Requested: 2026-03-06, username

## Gate

Agents must not permit network operations to block executor threads unless the user explicitly requests changing this gate.

## Justification

The user wants responsive shutdown; blocking executor threads would violate [REQ-responsive-shutdown](REQ-responsive-shutdown.md).

```

Use plain prose and only as much structure as needed. Metadata is type-specific, not universal.

Prefer Markdown links with the target ID as link text. Describe relationships accurately, for example `depends on`, `refines`, `implements`, `constrained by`, or `supersedes`. Add links that improve navigation or explain impact. Do not add relation sections mechanically; require reciprocal links only for the migration pairs below.

## Gradual changes and status

When agreed architecture, requirements, or functionality cannot be implemented atomically, add an optional `## Status` section to the applicable `ARCH-*`, `REQ-*`, or `SPEC-*` record so the record set still describes the codebase truthfully. Omit the section when the code is believed to be fully in sync with the record.

Place `## Status` immediately after the heading and required leading type-specific metadata, before substantive text. Status records implementation alignment, not authority; establish the requested end state and staged transition independently, under the record type's normal rules and the project's decision process.

Do not put `## Status` in `GATE-*`. Adoption, rollout, migration, progress, and current implementation coverage are not part of a gate. Track execution in the issue or planning system and describe independently important current structure or behavior in `ARCH-*` or `SPEC-*`. Every gate must have `Requested: ...` metadata before being checked in.

The section must concisely identify:

- the affected area and what the implementation currently does
- which parts of the record already apply and which do not
- justification, when it is not evident from the transition
- the intended resolution or transition, when known

Keep it as a current-state summary, not a progress log or task checklist. Link to the project's issue or planning system for detailed execution work.

An old and new status-bearing record may coexist while different parts of the code remain governed by each. Give both records a `## Status` section, link them to each other, and state precisely which scopes or behaviors each still describes. Use accurate relationship wording such as `partially supersedes`, `partially superseded by`, or `transitions to`; do not claim complete supersession prematurely.

A gate changes only when the user explicitly requests changing that gate and states the exact new constraint, not when rollout finishes. Do not retain or qualify an old `GATE-*` to track implementation progress. Let version-control history preserve a superseded gate, and describe independently important transitional structure or behavior in status-bearing records.

When an old record is retained solely to describe implementation that has not yet migrated to its successor, append `(obsolete)` to its heading title, for example `# SPEC-old-flow: Old flow (obsolete)`. Its status must identify the still-affected implementation. Do not label a record obsolete if it remains the agreed specification for an independent scope; narrow or split the record instead.

Once migration is complete, remove migration status sections from every record, and remove the superseded record unless it still describes independently current knowledge. Narrow or rewrite any retained predecessor and replace transitional relationship wording. Update references as part of the same change; version-control history preserves the obsolete record.

## Content boundaries

Linked Specs are not a planning system or general-purpose descriptive documentation. Create a record only for durable information substantial enough to affect future implementation, maintenance, or review. Keep one cohesive, independently referable subject per record.

There is no target record length or completeness threshold. Prefer omission over splitting. Splitting does not make incidental detail appropriate.

Prefer comments, API documentation, tests, or ordinary project documentation for local, mechanically evident, executable, or minor information.

Never edit, delete, merge, supersede, demote, or trim a `GATE-*` unless the user explicitly requests changing that gate. Moving its constraint elsewhere does not remove this requirement.

Do not add routine lifecycle metadata, and keep undecided future proposals in planning or issue systems.

Outside the deliberate gradual-change process above, correct editorial or mechanical errors, and synchronize exact semantic end states already explicitly requested by the requester in non-gate records, in every affected artifact you are authorized to edit; request synchronization of every affected artifact you are not authorized to edit. That request concerns the intended result, not the wording of the record. If code and a record disagree and the correct artifact is not immediately clear, treat the conflict as a substantive change under the rule below.

When a governing record blocks requested implementation or appears to require a substantive change, stop the affected work and promptly escalate to the task requester. Describe the conflict concisely and state that resolving it likely requires a user decision. Do not start additional review, research, planning, alternative exploration, or drafting unless, after receiving the escalation, the requester explicitly asks for specific further work; investigate only enough to identify and explain the conflict. Never use `## Status` to bless accidental drift.

Architectural changes should support the change's main goal. An unnecessary or out-of-scope architectural change requires an explicit user or maintainer request. Create a corresponding `GATE-*` only when the user explicitly requests one.

When strong technical, product, safety, or cost reasons undermine a `GATE-*` or `REQ-*`, escalate the conflict under the rule above instead of silently rewriting or disregarding it.

## Existing documentation

Linked Specs gives no special meaning to `ARCHITECTURE.md`, `design.md`, or similar files. Respect their project-defined purpose. Migrate and remove them only when they duplicate Linked Specs and are truly obsolete and unreferenced. Do not create compatibility indexes. Create migration shims only when requested.

Treat existing `DECISION-*` files as legacy documentation, not as gates. Preserve their filenames, IDs, links, and project-defined meaning until the user explicitly requests replacing a named legacy record with an exact gate. Never rename or convert one to `GATE-*` mechanically: establishing the replacement requires the same explicit user request, exact constraint, `## Gate`, `## Justification`, and request metadata as any new gate. Update references atomically as part of that requested migration; otherwise leave the legacy record intact.
