---
name: linked-specs-claims-verification
description: Use when asked to prove, falsify, independently verify, or re-verify a Linked Specs CLAIM-* property, or when a change affects its proof evidence. Maintains checked-in evidence in the claim's CLAIM-<short-slug>/ directory.
user-invocable: true
---

# Verifying Linked Specs Claims

Read `linked-specs` and `linked-specs-claims` first. This skill adds an explicit evidence workflow for a claim; it does not expand the claim record itself. `CLAIM-<short-slug>.md` holds the short property, local status when exceptional, and immediate assumptions. Its sibling `CLAIM-<short-slug>/` directory holds all proof and verification documentation.

A proof argues from the current code that the stated property follows if its immediate assumptions hold under an explicit model. Verification independently attacks that local implication. Both are evidence, not authority: code changes may invalidate them, and a proof never turns a claim into a gate.

Treat every immediate assumption as a premise. A linked claim contributes its exact property regardless of its status or evidence; do not verify it, inspect its descendants, or propagate its status into the claim under review. A falsified linked assumption can prevent the combined project properties from holding in practice, but it does not falsify the parent's conditional argument.

## Evidence layout

Use the claim's sibling directory, for example:

```text
specs/
├── CLAIM-single-writer.md
└── CLAIM-single-writer/
    ├── proof.md
    └── verification.md
```

Keep the names above unless a project convention needs additional narrowly named evidence files. Do not create an index. Keep every document specific to its claim, use relative links to code and tests where useful, and check it into version control with the claim or relevant code change.

`proof.md` contains the author's derivation. `verification.md` contains an independent verifier's result. The person or agent who wrote the proof must not be its sole verifier. A task that only needs the claim for implementation context does not need either file.

## Proving a claim

Derive the proof from the current code, tests, configuration, and deployment model; do not reconstruct it from memory. State the exact property and assumptions copied or linked from the claim record, then record only the evidence needed to establish or limit it:

1. **Scope** — code, configuration, interfaces, data, and execution paths the argument reads.
2. **Model and quantifiers** — the relevant inputs, actors, failure points, concurrency, and exact durable predicate. Enumerate a domain only when it can be checked or regenerated.
3. **Assumptions** — link to the claim record's assumptions and explain where each bounds the argument. Treat linked claims and direct premises alike as axioms, not facts this proof establishes. Read a linked claim only far enough to confirm the exact property being imported. If the argument needs another premise, add it to the claim record rather than smuggling it into a lemma.
4. **Argument** — short, numbered lemmas from the code and assumptions to the property. Cite the relevant source locations, tests, or mechanically regenerated enumerations. Label each lemma by the mechanism that would catch a regression: `type`, `schema`, `test`, `code`, `enum`, `claim`, or `assumption`.
5. **Residuals** — executions deliberately outside the claim's stated quantifiers, with the reason. A counterexample inside the stated property falsifies the proof; do not file it as a residual.
6. **Weakest links** — the least mechanically enforced lemmas and how future work can strengthen them.

Use `claim` when a lemma relies on the exact property of an immediately linked claim. Link its record and state the imported property. Do not require verification evidence for it and do not recursively traverse claim dependencies.

Do not manufacture a proof for a property that a type, schema constraint, or focused test already establishes locally unless the proof covers a distinct, load-bearing cross-cutting property. A proof should pay for its maintenance through a credible failure mode, a named residual, or a property whose preservation needs more context than its implementation provides.

## Verifying a proof

An independent verifier checks the argument against the code, not by rereading it sympathetically. Record the verification in `verification.md` with:

- the claim and proof revision or source state checked
- the verifier and date
- code, configuration, tests, and imported claims inspected
- attacks performed: source-level guards, ordering, error and exit paths, lock or transaction boundaries, concurrent interleavings, enumeration completeness, assumption sufficiency, and residual classification
- the result: `pass`, `provisional`, or `falsified`
- every material finding, counterexample, repair, or remaining uncertainty

`pass` means no falsification of the local implication was found at the recorded source state, not that the claim or its assumptions are globally verified. `provisional` means local verification has not completed or lacks needed evidence. `falsified` means the claim's conclusion is known not to hold in the current code even when its assumptions are granted; name the counterexample. Keep the claim record's `## Status` synchronized with these local results: remove `Unverified` after a pass, use `Unverified` for a provisional result, and add or retain `Falsified` for a current counterexample. Never copy a linked assumption's status into the parent. When the claim is retired or narrowed, carry decision-relevant counterexample material into replacement evidence when needed, then remove the retired claim and its evidence directory; do not keep an orphaned historical archive or silently delete evidence needed to resolve the discrepancy.

## Re-verification and change handling

When a change intersects a proof's scope or changes its model, claim assumptions, cited test, imported property, dependency, or deployment condition, identify the affected local coverage in the same change. Regenerate `enum` evidence, rerun named tests, or reread code-level arguments when needed to describe the changed coverage accurately. If no completed local assessment still covers the current source state, change the verdict to `provisional`, mark the claim `Unverified`, and record what requires re-verification.

A status or evidence change in an assumption does not stale parent evidence. When a linked claim's property changes semantically, inspect only its direct parents and check whether each still imports the intended premise. Re-verify a parent only when its imported premise or local argument changed. Do not continue into ancestors or descendants.

Stale evidence does not by itself block an otherwise authorized code change. Require a fresh independent verification when the task or project policy requires current verified evidence, or before recording a new `pass` verdict. Otherwise report the changed coverage and keep the evidence provisional until verification occurs.

Treat repeated staleness as a signal to strengthen enforcement: replace an enumeration with a lint or test, a code-reading lemma with a focused test, or a runtime convention with a type or schema constraint where practical. Keep the evidence shorter as enforcement becomes mechanical.

If verification finds that the stated claim does not hold even when its immediate assumptions are granted, report the counterexample promptly and mark the claim `Falsified`. Do not update the claim merely to match accidental behavior. Synchronize the code and claim only to an exact semantic end state the requester already explicitly requested; otherwise escalate whether to repair code, narrow or remove the claim, or deliberately change the intended property.
