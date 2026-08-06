---
name: linked-specs-claims
description: Use when reading, creating, or changing a Linked Specs CLAIM-* record, or when work must preserve a documented load-bearing project property. For proving or independently verifying a claim, also use linked-specs-claims-verification.
user-invocable: true
editor-notes: CLAIM-* intentionally uses a local verification status after its property statement instead of the generic migration status defined for standard non-gate records.
---

# Linked Specs Claims

Read `linked-specs` first. Claims add concise, load-bearing properties that the code in scope claims to hold. Ordinary work uses the property as context to uphold; use `linked-specs-claims-verification` only for explicit proof or verification.

## When to create a claim

Create a claim only when the requester explicitly asks for one; do not infer that request from implementation work, a review finding, or an apparently valuable property. It must describe an important property whose failure would materially harm the project and whose concise statement will help future work preserve it. Do not claim a desired feature, plan, implementation detail, generic quality goal, or fact already evident from a local type, API, test, or comment.

Broad root claims are useful when they give a precise project-specific meaning to a high-level property through their statement and immediate assumptions. For example, a production-readiness claim must define the supported operating envelope and the safety, reliability, operability, or maintenance properties that make the software production-ready. Do not substitute an unbounded assertion such as "the software is good" or "the software has no major bugs."

Claims are non-gate records. If code and a claim disagree, synchronize them only to an exact semantic end state the requester explicitly requested; otherwise preserve the discrepancy, document a falsification when appropriate, and escalate.

## Claim records

Store claims in the applicable `specs/` directory as repository-unique `CLAIM-<short-slug>.md` records.

A claim record contains a short, direct property statement and the material assumptions on which it rests. The claim asserts that its property holds if its immediate assumptions hold. Verification judges this local implication; it does not establish the assumptions.

An assumption may be:

- another project claim, linked with its record ID as the link text; or
- an external or not-yet-decomposed premise stated directly, such as a dependency behavior, protocol guarantee, mathematical result, deployment condition, or operator action.

Every linked claim must state a property that is a necessary premise of the parent, not merely a related property, category, or desirable quality. Use the linked claim's exact property as the premise regardless of whether that claim is unverified, falsified, or has verification evidence. Prefer a link without a paraphrase; if the parent imports only a qualified or narrower property, state that qualification explicitly.

Claims normally form a roughly pyramidal dependency graph, with a few broad roots supported by increasingly focused claims. Do not require parent links in child records: find direct parents by searching for references to the child's record ID. Do not require the graph to be acyclic or recursively traverse it during ordinary claim work.

Do not add metadata, rationale, proof, verdict, or implementation references. The claim record declares its property, local status, and assumptions; its sibling proof justifies the claim, treating those assumptions as axioms.

Use the normal Linked Specs leading heading followed by the claim:

```md
# CLAIM-production-ready: Supported releases are production-ready

Within the documented support envelope, supported releases provide the data
safety, failure visibility, recovery, and upgrade properties required for
unattended production use.

## Assumptions

- [CLAIM-committed-data-durable](CLAIM-committed-data-durable.md)
- Operational failures are reported through the documented monitoring interface.
- Supported upgrades preserve committed user data.
```

State a durable, falsifiable property precisely enough to judge whether a change preserves it and whether the immediate assumptions jointly support it. Include material qualifiers, such as the supported envelope, protected state, boundary, or concurrency condition, but not an implementation explanation. Give every material premise a separate assumption. Keep an assumption when it is necessary even if the project cannot test or prove it; remove it when the property does not rely on it.

An unlinked assumption can later become its own claim. Preserve its semantics when replacing it with a link:

```md
- [CLAIM-supported-upgrades-safe](CLAIM-supported-upgrades-safe.md)
```

Creating a linked claim refines the existing premise. Adding, removing, broadening, or narrowing a premise changes the parent claim's semantics and is not merely decomposition. When a claim's property changes semantically, search for its direct parents and keep their imported premises accurate. Do not recursively inspect ancestors.

## Status

Omit `## Status` when someone has completed a local assessment at the current source state and the claim is believed to hold if its immediate assumptions are true. The assessment may be informal; absence means only that no falsification is currently known, not that formal or recent verification exists.

Place a status section between the property statement and `## Assumptions`. Use it only for these exceptional local states:

```md
## Status

Unverified.
```

`Unverified` means no completed local assessment covers the claim and current source state. Use it for a new claim that was not assessed while being written, an incomplete or provisional verification, or a claim whose only assessment became stale after its local proof scope changed.

```md
## Status

Falsified: recovery can lose an acknowledged write when the journal fills.
```

`Falsified` means the claim's own conclusion is known not to hold in the current code even if its listed assumptions are granted. State the counterexample concisely and link a durable falsification document when useful. A falsified or unverified assumption does not change a parent's status. After a completed local assessment finds no current falsification, remove the status section. After repairing a falsified claim, change its status to `Unverified` until that assessment completes, then remove the section. Do not check in or retain verification reports as companion evidence.

## Companion evidence

A sibling `CLAIM-<short-slug>/proof.md` holds the checked-in argument for that claim. Optional `falsification-<short-slug>.md` files in the same directory explain current counterexamples that need more than the concise claim status. Verification always starts fresh and produces no checked-in verification report, but it may produce these durable falsification documents.

When work may affect a claim, find it through the applicable `specs/` directories, links, IDs, and targeted search. Read the property before designing or reviewing the change. Uphold it, and use `linked-specs-claims-verification` when the task requires evidence that it still holds. Do not propagate a claim's status through its parents or descendants.
