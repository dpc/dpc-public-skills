---
name: skill-review
description: Use when reviewing a new, changed, or existing skill in this repository.
editor-notes: This skill is intentionally repository-specific because it reviews this repository's own skill corpus and conventions.
---

# Skill Review

Review the skill as instructions that must reliably change an agent's behavior, not as ordinary prose. Do not edit the reviewed skill.

Read the reviewed skill, applicable `AGENTS.md` files, and any skills it extends, invokes, overlaps, or appears to contradict. When reviewing a change, also read its diff. Inspect other skills only when they provide a useful consistency check.

## Review priorities

Check for:

- **Contradictions:** Find rules that conflict within the skill or with applicable repository guidance and related skills. Check whether scope, precedence, or an explicit exception resolves the apparent conflict.
- **Behavioral precision:** Flag instructions whose actor, trigger, action, ordering, authority, exception, or required output is unclear. Distinguish mandatory behavior from advice. Use plausible scenarios to expose ambiguous branches or missing decisions.
- **Focus and economy:** Flag fluff, repetition, generic advice, unnecessary rationale, exhaustive examples, and rules already inherited from applicable instructions. Ask whether each section changes a decision or action. Prefer one authoritative rule over several partial restatements, and request deletion unless the text constrains judgment or prevents a likely mistake.
- **Plain wording:** Flag confusing, vague, inflated, or impressive-sounding language and request direct wording. Also flag undefined terms, overloaded labels, buried qualifications, and sentences that permit materially different interpretations.
- **Discovery and scope:** Ensure the front-matter description states when to use the skill in terms an agent or user is likely to search for. Check that the body stays within that purpose, defines important exclusions, and does not claim broader authority than intended.
- **Workflow completeness:** Follow the workflow from trigger to completion. Look for missing prerequisites, unsafe ordering, dead ends, impossible requirements, absent escalation paths, and output rules that omit information the recipient needs.
- **Repository hygiene:** Flag violations of applicable `AGENTS.md` rules, including public safety, setup independence, discovery-oriented descriptions, and documented intentional exceptions. Check names, links, referenced skills, front matter, and examples for consistency and accuracy.

Do not request additions merely to make the skill comprehensive.

## Findings

Report only actionable findings. For each one, include:

- severity: `major`, `warning`, or `nit`;
- the exact location;
- the conflicting, ambiguous, redundant, or missing behavior;
- a concrete failure scenario or interpretation when useful; and
- the requested outcome, preferring deletion or simpler wording when sufficient.

Classify severity by consequence, not by which rule the skill violates. Use `major` when the skill can direct harmful or substantially wrong behavior, cannot reliably achieve its stated purpose, or violates a repository requirement in a way that materially compromises safety, correctness, or purpose. Use `warning` for material ambiguity, contradiction, redundancy, workflow gaps, or lower-impact requirement violations. Use `nit` only for optional polish.

End with `PASS` when no `major` or `warning` findings remain; otherwise end with `FAIL`. Do not list clean review areas or narrate the review process.
