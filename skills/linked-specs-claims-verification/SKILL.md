---
name: linked-specs-claims-verification
description: Use when specifically asked to author a proof for a Linked Specs CLAIM-* property; independently verify, re-verify, or try to falsify it; or maintain proof or falsification artifacts affected by an authorized change without re-verifying the claim.
user-invocable: true
editor-notes: |
  Claim verification intentionally serves as the review for changes made
  during that verification, so those changes are exempt from separate external
  review. It may also create the minimum supporting claims needed to locate a
  discovered falsification, as an exception to the normal explicit
  claim-creation rule.
---

# Verifying Linked Specs Claims

Read `linked-specs` and `linked-specs-claims` first. This skill adds a proof and verification workflow for a claim; it does not expand the claim record itself. `CLAIM-<short-slug>.md` holds the short property, local status when exceptional, and immediate assumptions. Its sibling directory holds the durable proof and any current falsification documents.

A proof justifies the claim given the current state of the codebase, treating its immediate assumptions as axioms under an explicit model. For a broad compositional claim, that is an argument that the assumptions cover every material aspect of the conclusion. For an implementation-grounded claim, it is an argument from the current code. Verification independently attacks the appropriate argument. A proof is evidence, not authority: relevant changes may invalidate it, and it never turns a claim into a gate.

Treat every immediate assumption as a premise. A linked claim contributes its exact property regardless of its status or evidence; do not verify it, inspect its descendants except for the narrow falsification-localization procedure below, or propagate its status into the claim under review. A falsified linked assumption can prevent the combined project properties from holding in practice, but it does not falsify the parent's conditional argument.

Verification is time-consuming and is itself a review. Start the fresh verification workflow only when the requester specifically asks to verify, re-verify, or try to falsify the claim. A request to prove the claim authorizes proof authoring only, not independent verification. Ordinary implementation, code review, proof staleness, and evidence maintenance do not authorize fresh verification. Changes made as part of the requested verification do not require a separate external review. Apply the normal authorization rules below for semantic changes, and run the ordinary tests and mechanical checks for any files changed.

## Abstraction boundary

Verify exactly the local implication from the claim's immediate assumptions to its property. Work at that level of abstraction throughout the assessment: grant every immediate assumption in its exact stated form. Do not test whether an assumption holds in the project, inspect its proof or verification evidence, descend into linked claims except to localize an already-discovered counterexample as specified below, or use a failure of an assumption as an attack on the claim under verification. Inspect implementation only for parts of the local implication that no immediate assumption abstracts away.

Classify every discovered counterexample at the lowest claim level whose own local implication it attacks:

1. Ask whether the counterexample remains possible while every immediate assumption of the current claim is granted. Only then can it falsify the current claim.
2. If the counterexample instead shows that one or more assumptions fail in practice, do not change the current claim's verdict or store the falsification with it. Classify every independently implicated assumption path; do not choose one arbitrarily.
3. For attribution only, read the property and immediate assumptions of an implicated linked claim and reclassify the already-discovered evidence at that level. Do not read its proof, status, verification evidence, or source; derive new attacks; or inspect unrelated descendants. If its conclusion fails while its immediate assumptions remain granted, select that claim as an attribution target. If the evidence instead implicates one or more of its assumptions, continue separately down each implicated path.
4. Track visited claim IDs on each path. Stop at a repeated ID, an unlinked premise, or any level where the existing evidence cannot establish the local classification. Report the cycle, unresolved premise, or uncertainty; do not mark that claim `Falsified`, invent a deeper attack, or continue speculatively.
5. If no claim states a demonstrated failed property precisely enough, create the minimum lower-level claim or claim chain needed to locate it. Mark a new claim `Falsified` only when the already-discovered evidence disproves its conclusion while its immediate assumptions remain granted; otherwise mark it `Unverified` and report the unresolved attribution. A provisional placement uses these normal statuses and may be refined later; do not add a separate provisional status.
6. Use semantics-preserving links when a new claim decomposes an existing direct assumption. If linking it would change an existing claim's semantics, leave that parent unchanged and report the missing relationship for an explicit decision.
7. After classification, read each attribution target's status and falsification links only to persist the result. Preserve its existing counterexamples and links without reassessing them, replace `Unverified` with `Falsified` when necessary, and add the new concise counterexample or durable falsification document. Do not inspect its proof or other verification evidence, treat this persistence as verification of that claim, or propagate its status to parents.

For example, a broken backup restore for component X belongs on a focused claim that restore permits component X to resume operation. It does not falsify a component-level or project-level production-readiness claim that imports working restore as an assumption. Report the practical impact separately from the local verdict.

## Evidence layout

Use the claim's sibling directory, for example:

```text
specs/
├── CLAIM-single-writer.md
└── CLAIM-single-writer/
    ├── proof.md
    └── falsification-reentrant-callback.md
```

Keep `proof.md` unless a project convention requires another name. Name each durable counterexample `falsification-<short-slug>.md`, using the slug to identify the failure. Do not create an index or `verification.md`. Keep every artifact specific to its claim, use relative links to code and tests where useful, and check it into version control with the claim or relevant code change.

`proof.md` contains the author's derivation and may point to useful ways to test or inspect it. Verification results are disposable work output: report them to the requester and update the claim's status when required, but do not check them in. If a legacy `verification.md` exists, leave it unread until the fresh assessment is complete and reported. Then inspect it only to preserve still-relevant counterexamples, uncertainties, repairs, or proof limitations in the claim status, proof, or a falsification document, and remove it after preserving that durable information. The person or agent who wrote the proof must not be its sole verifier. A task that only needs the claim for implementation context does not need a proof or verification.

## Proving a claim

First classify what connects the assumptions to the conclusion:

- For a **compositional claim**, such as "`X` is production-ready," the immediate assumptions define the material aspects of the broad property. Prove that they are individually relevant and jointly sufficient across the stated operating envelope. Systematically look for an important aspect not covered by an assumption. Do not pull in arbitrary source details: implementation analysis cannot establish that an umbrella claim's premise set is complete.
- For an **implementation-grounded claim**, the conclusion follows from concrete behavior. Derive the proof from the current code, tests, configuration, and deployment model; do not reconstruct it from memory.
- For a mixed claim, separate its compositional and implementation-grounded steps and use the corresponding method for each. If this cannot be done cleanly, report the needed decomposition or premise. Change the claim only when the requester has already authorized that exact semantic end state.

State the exact property and assumptions copied or linked from the claim record, then record only the evidence needed to establish or limit it:

1. **Scope** — the operating envelope and logical dimensions considered; for implementation-grounded steps, also name the code, configuration, interfaces, data, and execution paths read.
2. **Model and quantifiers** — the relevant inputs, actors, failure points, concurrency, and exact durable predicate. Enumerate a domain only when it can be checked or regenerated.
3. **Assumptions** — link to the claim record's assumptions and explain where each bounds the argument. Treat linked claims and direct premises alike as axioms, not facts this proof establishes. Read a linked claim only far enough to confirm the exact property being imported. If the argument needs another premise, report it rather than smuggling it into a lemma; add it only when the requester has already authorized that exact semantic change.
4. **Argument** — for a compositional step, map the material dimensions of the conclusion to assumptions and record the challenge used to search for omissions. For an implementation-grounded step, give short, numbered lemmas from the code and assumptions to the property and cite relevant source locations, tests, or mechanically regenerated enumerations. Label implementation lemmas by the mechanism that would catch a regression: `type`, `schema`, `test`, `code`, `enum`, `claim`, or `assumption`.
5. **Residuals** — cases deliberately outside the claim's stated quantifiers, with the reason. A counterexample inside the stated property falsifies the proof; do not file it as a residual.
6. **Weakest links** — the least convincing or least mechanically enforced steps and how future work can strengthen them.

Use `claim` when a lemma relies on the exact property of an immediately linked claim. Link its record and state the imported property. Do not require verification evidence for it and do not recursively traverse claim dependencies.

Do not manufacture a proof for a property that a type, schema constraint, or focused test already establishes locally unless the proof covers a distinct, load-bearing cross-cutting property. A proof should pay for its maintenance through a credible failure mode, a named residual, or a property whose preservation needs more context than its implementation provides.

## Verifying a claim

Start every verification from scratch. Throughout the fresh-assessment phase, do not read a previous verification report, use its attack list as a checklist, or treat an earlier pass as evidence. Read the claim, its current proof, and the current project state, then independently derive and report attacks against the local implication. Only after reporting the result may companion-evidence maintenance inspect a legacy report under the migration rule above.

Match the attack to the claim:

- For a compositional claim, grant every immediate assumption and try to construct a relevant scenario in which they all hold but the conclusion fails. Search for an omitted safety, reliability, operability, security, maintenance, or project-specific dimension within the stated envelope. Challenge whether each stated premise has the logical strength needed and whether the set is jointly sufficient, never whether a premise is true in practice. Do not substitute a source-code survey for this completeness attack.
- For an implementation-grounded claim, inspect only the code, configuration, tests, and execution model not abstracted by an immediate assumption. Attack source-level guards, ordering, error and exit paths, lock or transaction boundaries, concurrent interleavings, enumeration completeness, assumption sufficiency, and residual classification as relevant.
- For a mixed claim, perform both attacks only on their corresponding steps.

Report the claim and source state checked, attacks performed, result, and every material counterexample or remaining uncertainty to the requester. Use `pass`, `provisional`, or `falsified`, but do not save this report under the claim directory.

`pass` means no falsification of the local implication was found at the checked state, not that the claim or its assumptions are globally verified. For a compositional claim, this means the verifier could identify no material missing premise or counterexample after the completeness attack. `provisional` means local verification has not completed or lacks needed evidence. `falsified` means the conclusion can fail even when the assumptions are granted; name the counterexample. Keep the claim record's `## Status` synchronized with these local results: remove `Unverified` after a pass, use `Unverified` for a provisional result, and add or retain `Falsified` for a current counterexample. Never copy a linked assumption's status into the parent. When the claim is retired or narrowed, preserve decision-relevant counterexample material in replacement records or evidence when needed, then remove the retired claim and its companion directory.

When a falsification needs more explanation than the concise status, extract it from the disposable report into `falsification-<short-slug>.md`. State the counterexample, the granted assumptions, the affected source state and conditions, why the conclusion fails, and reproduction evidence or stable links to it. Keep distinct counterexamples in distinct files and link them from the claim status when useful. These are falsification evidence, not saved verification reports: omit verifier identity, attack logs, pass coverage, and unrelated uncertainty.

A bad lemma, incomplete model, stale citation, or misclassified residual makes the proof inaccurate even when it does not falsify the claim. Do not leave that diagnosis only in the disposable report. Correct or remove the bad proof material when the task authorizes that exact update. Otherwise add a prominent `Stale proof` notice with the reason at the start of `proof.md`, mark the claim `Unverified`, and escalate the needed repair. Do not record `pass` or remove `Unverified` while the durable proof is known to be inaccurate.

## Re-verification and change handling

When a change intersects a proof's scope or changes its model, claim assumptions, cited test, imported property, dependency, deployment condition, or compositional coverage, identify the affected local argument in the same change. Update only the affected argument and its existing evidence, regenerate `enum` evidence, and rerun named tests as needed to describe the proof accurately. Do not conduct a fresh completeness attack, search for new counterexamples, or conclude that the local implication passes. Mark the claim `Unverified` when the change is outside the state covered by its last verification, and report what specifically requested verification would need to assess.

When a change intersects a current falsification's source path, conditions, or reproducer, rerun only its existing reproducer and synchronize the artifact and claim status in the same change. Do not broaden that check into a fresh attack or search for another counterexample. Retain `Falsified` while an existing reproducer still demonstrates any documented or concise counterexample. If the reproducer no longer demonstrates the affected counterexample or cannot establish whether it remains, remove its no-longer-current artifact. If no other current counterexample remains documented, mark the claim `Unverified`.

A status or evidence change in an assumption does not stale parent evidence. When a linked claim's property changes semantically, inspect only its direct parents and check whether each still imports the intended premise. If a parent's imported premise or local argument changed, mark it `Unverified` unless specifically requested re-verification completes. Do not continue into ancestors or descendants.

A stale proof does not by itself block an otherwise authorized code change. Perform fresh independent verification only when specifically requested. Otherwise report the changed coverage and leave the claim `Unverified`; removing `Unverified` must wait for a specifically requested verification.

Treat repeated staleness as a signal to strengthen enforcement: replace an enumeration with a lint or test, a code-reading lemma with a focused test, or a runtime convention with a type or schema constraint where practical. Keep the evidence shorter as enforcement becomes mechanical.

If verification finds that the stated claim does not hold even when its immediate assumptions are granted, report the counterexample promptly, mark the claim `Falsified`, and create durable falsification evidence when the counterexample is nontrivial. Do not update the claim merely to match accidental behavior. Synchronize the code and claim only to an exact semantic end state the requester already explicitly requested; otherwise escalate whether to repair code, narrow or remove the claim, or deliberately change the intended property. When code changes eliminate a documented counterexample, preserve any useful regression mechanism in the proof or tests and remove its falsification file. Retain `Falsified` if another current counterexample remains; otherwise change the status to `Unverified` until specifically requested verification passes.
