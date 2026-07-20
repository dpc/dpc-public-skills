---
name: linked-specs-review
description: Use when reviewing code or documentation in a project that adopts Linked Specs, either as a focused review or the Linked Specs pass within maintainability review.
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

1. Identify the change's stated goal, changed surfaces and behavior, affected records, and evidence of relevant approval.
2. Find and read the governing and dependent records, applicable additional record-type skills, and relevant legacy documentation using the review scope above.
3. Determine whether the change alters documented architecture, decisions, requirements, or functionality.
4. Compare the intended behavior, records, code, and tests; identify required record additions, edits, moves, renames, or deletions.
5. Perform a final pass for missing links, stale references, undocumented exceptions, and architectural changes outside the main goal.

When a record blocks requested implementation or appears to require a substantive change, report the conflict promptly to the task requester and state that resolving it likely requires a user decision. Do not turn the finding into additional review, research, planning, alternative exploration, or drafted record changes unless, after receiving the escalation, the requester explicitly asks for specific further work. Investigate only enough to identify and explain the conflict.

Review-only agents never edit files. They may request editorial or mechanical fixes. They may request semantic changes only when the requester already explicitly approved the exact semantic end state; this concerns the intended result, not the wording of the record. Request changes by record ID or path and describe the required semantic delta. Provide exact wording only when wording itself matters or ambiguity would otherwise remain. For a new record, give its intended type, ID, scope, purpose, and required content rather than a complete draft by default. Implementation agents may update code and records only within their explicit authorization; responsibility for documentation alone does not authorize source edits.

## Coverage review

Linked Specs should capture important, durable, independently useful project knowledge without attempting to describe everything.

Check whether the change needs:

- an `ARCH-*` update for changed components, boundaries, dependency direction or layering, ownership or mutation authority, data flow, interfaces, or invariants
- a `DECISION-*` record only for a major, durable decision that governs implementation, has actually been made, and remains important beyond the implementing change
- a `REQ-*` update when an external obligation, its strength, source, justification, or exception changes
- a `SPEC-*` update when cohesive functionality or externally observable behavior changes

Also check whether an applicable additional skill calls for a non-standard record type.

When reviewing tests, consider requesting a comment or doc comment that cites a relevant `ARCH-*`, `DECISION-*`, `REQ-*`, or `SPEC-*` record describing the behavior under test. If no suitable record can be found, consider whether the behavior warrants creating one.

Do not demand a record for local implementation details, mechanically evident behavior, ordinary API documentation, or minor choices.

A change having design rationale does not by itself justify a `DECISION-*`. Reject a decision record whose primary purpose is to describe the implementation or to propose, design, or plan it, even when it discusses alternatives and rationale. `Authority: unconfirmed` does not turn a proposal into a decision. Keep proposed approaches, file-level designs, steps, sequencing, task breakdowns, and progress in the planning or issue system; an implementation plan may cite an existing decision as a constraint.

Normally request a new decision record only after a user or maintainer has made a major, durable decision and asks that it be recorded, or when the review is explicitly covering existing decisions. A request to implement something is not by itself a request for a decision record.

Conversely, do not let important cross-cutting behavior remain scattered through code merely to avoid writing a spec.

Check the default `ARCH-<project-or-component-name>` overview when the change affects the overall shape of that project or component.

## Common pitfalls

Linked Specs are not a planning system or general-purpose descriptive documentation. When another agent treats them that way, explicitly remind the agent to keep planning in the planning system and ordinary documentation near the artifacts it describes.

### Turning a decision into a design document

A `DECISION-*` record exists to preserve a meaningful governing decision so it is applied consistently and not reverted casually or accidentally. Keep it centered on what humans consciously decided, why they decided it, the important alternatives and tradeoffs they considered, and who made the decision when. Its authority metadata must accurately qualify anything that cannot be traced to a confirmed human decision.

Reject records whose real purpose is to describe, design, or plan an implementation. Move implementation descriptions to appropriate architecture, specification, API, or code documentation, and keep proposals, task breakdowns, and execution details in the planning system. Content that does not help future readers understand and uphold the decision does not belong in the decision record.

### Turning architecture into an inventory

An `ARCH-*` overview should expose the most important high-level topology—major components, boundaries, relationships, dependency direction, ownership, and flows—so a reader can orient quickly. Do not bury that map under an inventory of files, APIs, data structures, or other nuts-and-bolts details.

When lower-level architecture is durable and independently useful, decompose it into focused component or subsystem records and link them from the overview. This lets readers load detail progressively only when their work requires it.

### Using a functional spec as remote documentation

Require every `SPEC-*` to contain a `## Record justification` section identifying the distributed implementation areas and explaining why documentation beside any one of them cannot describe the complete behavior coherently. Validate the claim rather than accepting boilerplate. If the implementation is reasonably localized, reject the record and request local documentation instead.

### Letting records grow unchecked

Treat every record's size and detail as a review concern, not just records near the structural split threshold. Actively shorten records while working on them: remove repetition, mechanically evident facts, incidental implementation detail, and prose that does not preserve independently useful project knowledge. Split substantial cohesive subtopics into focused records; do not merely move low-value detail elsewhere.

## Agreement, gradual change, and drift

The existence of a record means that its specification and optional `## Status` section together describe the current system. Do not introduce routine proposal or lifecycle metadata.

When code and a record disagree:

1. check whether an accurate `## Status` section identifies a deliberate incomplete transition
2. correct or request correction of editorial or mechanical errors and exact semantic end states already explicitly approved by the requester
3. otherwise report the conflict promptly to the task requester and state that resolving it likely requires a user decision
4. do not investigate or propose a resolution unless, after receiving the escalation, the requester explicitly asks for specific further work

Do not rewrite a spec merely to bless accidental, harmful, or unjustified behavior.

Treat a recorded status qualification as a deliberate, scoped deviation, not as automatic permission. Verify that it states:

- the affected area
- actual behavior
- which parts of the record do and do not apply
- justification, when it is not evident from the transition
- intended resolution, when known

Status does not establish approval. Verify independent evidence that the end state and staged transition were intentionally approved under the record type's authority rules and the project's decision process. In particular, a future-facing `DECISION-*` end state must have `Authority: confirmed, ...`. Do not accept `inferred` or `unconfirmed` as proposal statuses; future-facing proposals belong in the planning system.

When old and new records coexist during migration, verify that both have status sections, link to each other, partition their currently applicable scope or behavior unambiguously, and do not claim complete supersession prematurely. An old record retained solely for unmigrated implementation must have `(obsolete)` at the end of its heading; a record that remains independently authoritative must instead be narrowed or split. When migration is complete, request removal of obsolete status sections and superseded records, and rewriting of any retained predecessor.

Report status qualifications that are stale, unjustified, broader than stated, or being normalized into permanent behavior without updating the specification.

## Authority and judgment

For each affected `DECISION-*` record, verify that its `Authority:` line reflects its actual authority:

- inferred choices are embodied by the code, but have no discovered explicit decision source
- unconfirmed choices lack explicit human approval
- confirmed choices identify the human or humans who explicitly approved them, typically the user

Verify that inferred and unconfirmed records describe major current choices already embodied by the implementation, not proposed future choices or implementation plans.

An agent's judgment or another agent's approval cannot confirm a decision. A substantive change to a confirmed choice invalidates the old confirmation. Set `Authority: unconfirmed` until fresh human approval is recorded. Editorial corrections that do not alter the choice do not invalidate confirmation.

Do not treat confirmed decisions or external requirements as beyond question. When there are strong technical, product, safety, or cost reasons to challenge a `DECISION-*` or `REQ-*` record, promptly escalate the known conflict and state that resolving it likely requires a user decision. Do not independently research alternatives, plan a resolution, or draft record changes unless, after receiving the escalation, the task requester explicitly asks for specific further work.

Never silently disregard or rewrite an authoritative record. An approved resolution must explicitly synchronize every affected artifact.

## Architectural change control

Architectural changes must directly support and be necessary to the change's stated main goal. Otherwise they may proceed only with explicit user or maintainer approval and a corresponding `DECISION-*` record; do not hide architectural expansion inside a narrower change.

Also check that the resulting `ARCH-*` records describe the new current shape and link to the decision where the rationale matters.

If the stated goal or required approval evidence cannot be found, report an open gap rather than guessing.

## Structural checks

Verify affected records for:

- a repository-unambiguous ID matching the filename
- a leading `# <ID>: <title>` heading whose ID matches the filename
- a standard type (`ARCH`, `DECISION`, `REQ`, or `SPEC`) or a non-standard type described by an applicable additional skill
- placement that follows the code's locality and ownership
- links whose paths and IDs resolve
- relationship wording that matches the actual relationship
- optional `## Status` sections that are necessary, current, and complete, and absent when implementation is fully aligned
- `## Status` placement before substantive specification text
- a required `## Record justification` section in every `SPEC-*`, placed after any `## Status` and before the functional description
- `(obsolete)` at the end of a predecessor's heading when it is retained only for unmigrated implementation
- stale references after renames
- excessive atomization or unrelated subjects combined in one record
- records above roughly 200 lines that have clear, independently useful sub-parts worth splitting
- index files
- redirect or tombstone files without a concrete need, or migration shims without explicit request

Outside the required reciprocal links between migration predecessors and successors, require only links that improve navigation, explain constraints, or clarify change impact.

When legacy `ARCHITECTURE.md`, `design.md`, or similar files exist, first determine their project-defined purpose. Recommend migration and removal only when they duplicate Linked Specs, are truly obsolete, and all references can be updated.

## Response format

Report:

1. **Specs checked:** relevant records and source areas read.
2. **Spec changes needed:** give editorial or mechanical fixes, and semantic additions, edits, moves, renames, or deletions whose exact semantic end state the requester already explicitly approved; for unresolved substantive changes, report the escalation instead of proposing a resolution; say none when appropriate.
3. **Findings:** actionable code/spec disagreements, missing coverage, unjustified exceptions, authority problems, or architectural-control violations. For each non-blocking finding, give severity, location, evidence, exact requested fix, and whether it was introduced or worsened by the change. For unresolved blockers, give the conflict and needed escalation without inventing a fix. Report pre-existing issues separately.
4. **Open gaps:** intended behavior or authority that could not be determined safely.

When there are no findings, say why the implementation and affected records remain consistent.
