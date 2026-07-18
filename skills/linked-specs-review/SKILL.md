---
name: linked-specs-review
description: Review code and documentation against the Linked Specs governing them, including coverage, drift, migration status, authority, scope, and architectural-change approval. Use for focused Linked Specs review or as the Linked Specs pass within maintainability review.
user-invocable: true
---

# Linked Specs Review

## Goal

Ensure that relevant Linked Specs are sufficient, internally coherent, and synchronized with the code they govern, including accurate status qualifications during gradual changes. Detect undocumented project knowledge, code/spec drift, unjustified deviations, and changes that exceed their approved intent.

This review uses the conventions from `linked-specs` and `linked-specs-updating` rather than restating them in project documentation.

## Review scope

Review Linked Specs affected by:

- directly changed behavior, structure, interfaces, or documentation
- every applicable `specs/` directory along a changed path's scope hierarchy
- deliberately otherwise placed governing records found through links or targeted text search
- records linked from or to a changed record when the relationship may be affected
- records governing downstream consumers affected by changes to public interfaces, persisted data, protocols, events, or shared state
- applicable project-defined legacy architecture or design documentation that still has a distinct purpose

Do not read every spec indiscriminately. Use changed paths, record IDs, filesystem search, text search, and existing links to identify the relevant graph.

Linked Specs review owns the quality and consistency of the records, not every concern described by them. Report source, test, product, security, or reliability problems through the appropriate review or requesting agent.

## Workflow

1. Identify the change's stated main goal, changed code and surfaces, affected behavior and data, changed records, and evidence of relevant user or maintainer approval.
2. Find every applicable `specs/` directory along changed paths, including justified deeper scopes and deliberately otherwise placed governing records.
3. Read the relevant standard records and any non-standard record types described by applicable additional skills before judging the implementation.
4. Search governing directories for legacy architecture or design documentation and determine its project-defined purpose before deciding whether it applies.
5. Follow meaningful links to governing and dependent records.
6. Determine whether the change alters documented architecture, decisions, requirements, or functionality.
7. Compare the intended behavior, records, code, and tests.
8. Identify specific record additions, edits, moves, renames, or deletions needed.
9. Perform a final pass for missing links, stale references, undocumented exceptions, and architectural changes outside the main goal.

Review-only agents never edit files. Request changes by record ID or path and describe the required semantic delta. Provide exact wording only when wording itself matters or ambiguity would otherwise remain. For a new record, give its intended type, ID, scope, purpose, and required content rather than a complete draft by default. Implementation agents may update code and records only within their explicit authorization; responsibility for documentation alone does not authorize source edits.

## Coverage review

Linked Specs should capture important, durable, independently useful project knowledge without attempting to describe everything.

Check whether the change needs:

- an `ARCH-*` update for changed components, boundaries, dependency direction or layering, ownership or mutation authority, data flow, interfaces, or invariants
- a `DESIGN-*` record for a major deliberate choice or architectural change
- a `REQ-*` update when an external obligation, its strength, source, justification, or exception changes
- a `SPEC-*` update when cohesive functionality or externally observable behavior changes

Also check whether an applicable additional skill calls for a non-standard record type.

When reviewing tests, consider requesting a comment or doc comment that cites a relevant `ARCH-*`, `DESIGN-*`, `REQ-*`, or `SPEC-*` record describing the behavior under test. If no suitable record can be found, consider whether the behavior warrants creating one.

Do not demand a record for local implementation details, mechanically evident behavior, ordinary API documentation, or minor choices. Conversely, do not let important cross-cutting behavior remain scattered through code merely to avoid writing a spec.

Check the default `ARCH-<project-or-component-name>` overview when the change affects the overall shape of that project or component.

## Agreement, gradual change, and drift

The existence of a record means that its specification and optional `## Status` section together describe the current system. Do not introduce routine proposal or lifecycle metadata.

When code and a record disagree:

1. determine whether an accurate `## Status` section identifies a deliberate incomplete transition; otherwise determine whether the code drifted, the record is wrong, or the intended behavior is unclear
2. request correction of whichever artifact is wrong in the same change, or correct it when authorized
3. when intended behavior itself changes, request updates to the code and every affected record, or update them when authorized
4. request clarification when correction would make an unconfirmed product or architectural decision

Do not rewrite a spec merely to bless accidental, harmful, or unjustified behavior.

Treat a recorded status qualification as a deliberate, scoped deviation, not as automatic permission. Verify that it states:

- the affected area
- actual behavior
- which parts of the record do and do not apply
- justification, when it is not evident from the transition
- intended resolution, when known

Status does not establish approval. Verify independent evidence that the end state and staged transition were intentionally approved under the record type's authority rules and the project's decision process. In particular, a future-facing `DESIGN-*` end state must have `Authority: confirmed, ...`; inferred or unconfirmed proposals remain in the planning system.

When old and new records coexist during migration, verify that both have status sections, link to each other, partition their currently applicable scope or behavior unambiguously, and do not claim complete supersession prematurely. An old record retained solely for unmigrated implementation must have `(obsolete)` at the end of its heading; a record that remains independently authoritative must instead be narrowed or split. When migration is complete, request removal of obsolete status sections and superseded records, and rewriting of any retained predecessor.

Report status qualifications that are stale, unjustified, broader than stated, or being normalized into permanent behavior without updating the specification. Undecided future proposals belong in the project's planning or issue process; an agreed end-state record may precede full implementation only when its status makes every known current deviation clear.

## Authority and judgment

For each affected `DESIGN-*` record, verify that its `Authority:` line reflects its actual authority:

- inferred choices have no discovered explicit approval
- unconfirmed choices lack explicit human approval
- confirmed choices identify the human or humans who explicitly approved them, typically the user

An agent's judgment or another agent's approval cannot confirm a decision. A substantive change to a confirmed choice invalidates the old confirmation. Set `Authority: unconfirmed` until fresh human approval is recorded. Editorial corrections that do not alter the choice do not invalidate confirmation.

Do not treat confirmed decisions or external requirements as beyond question. When there are strong technical, product, safety, or cost reasons to challenge a `DESIGN-*` or `REQ-*` record, explain:

- the conflict or newly discovered cost
- the underlying goal or authority
- the proposed alternative
- which records and implementation would change
- whose approval is needed

Never silently disregard or rewrite an authoritative record.

## Architectural change control

Architectural changes should directly support the stated main goal of the change.

An architectural change outside, or not necessary to, that goal is incidental and may proceed only with explicit user or maintainer approval and a corresponding `DESIGN-*` record. Do not allow architectural expansion to hide inside a narrower implementation change.

Also check that the resulting `ARCH-*` records describe the new current shape and link to the decision where the rationale matters.

If the stated goal or required approval evidence cannot be found, report an open gap rather than guessing.

## Structural checks

Verify affected records for:

- a repository-unambiguous ID matching the filename
- a leading `# <ID>: <title>` heading whose ID matches the filename
- a standard type (`ARCH`, `DESIGN`, `REQ`, or `SPEC`) or a non-standard type described by an applicable additional skill
- placement that follows the code's locality and ownership
- links whose paths and IDs resolve
- relationship wording that matches the actual relationship
- optional `## Status` sections that are necessary, current, and complete, and absent when implementation is fully aligned
- `## Status` placement before substantive specification text
- `(obsolete)` at the end of a predecessor's heading when it is retained only for unmigrated implementation
- stale references after renames
- excessive atomization or unrelated subjects combined in one record
- records above roughly 200 lines that have clear, independently useful sub-parts worth splitting
- ordinary index, redirect, or tombstone files added without a concrete need
- compatibility indexes or migration shims added without explicit request

Do not require reciprocal links mechanically. Require only links that improve navigation, explain constraints, or make change impact clearer.

When legacy `ARCHITECTURE.md`, `design.md`, or similar files exist, first determine their project-defined purpose. Recommend migration and removal only when they duplicate Linked Specs, are truly obsolete, and all references can be updated.

## Response format

Report:

1. **Specs checked:** relevant records and source areas read.
2. **Spec changes needed:** record IDs or paths and the required semantic additions, edits, moves, renames, or deletions; say none when appropriate.
3. **Findings:** actionable code/spec disagreements, missing coverage, unjustified exceptions, authority problems, or architectural-control violations. For each, give severity, location, evidence, exact requested fix, and whether it was introduced/worsened by the change or is pre-existing.
4. **Open gaps:** intended behavior or authority that could not be determined safely.

Report pre-existing issues separately from change findings.

When there are no findings, say why the implementation and affected records remain consistent.
