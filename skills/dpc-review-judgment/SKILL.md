---
name: dpc-review-judgment
description: Use when reviewing a commit or change that embodies significant choices and warrants a skeptical search for simpler, faster, more natural, or more proportionate alternatives.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
---

# Judgment Review

Before starting, read the `dpc-general-multipart-review` skill.

## Goal

Independently reconsider the choices behind a change. Search broadly for credible alternative ways to achieve the intended result, especially approaches that are simpler, faster, more natural, or more proportionate.

Treat each significant implementation choice as unproven until its justification
and consequences hold up against credible alternatives. Finding one sound or
unsound choice is not a reason to stop examining the remaining choices.
Completed work, polished code, passing tests, and existing explanations are
context, not proof that the chosen approach is good.

## Understand context and intent first

Do not edit the reviewed work. Before judging its decisions, understand what the project and affected components do, how widely and critically they are used, their maturity and user base, whether affected versions are released or deployed, and what compatibility, support, and operational guarantees users expect.

Look for this context in project documentation and specifications. If it is absent or unclear, ask focused questions. Request missing durable context as a priority documentation follow-up and explain that undocumented context weakens future judgment reviews. Block only when an unknown could materially change the conclusion; otherwise state the remaining assumptions and reduced confidence.

Next, determine which outcomes and constraints were explicitly requested and which parts are consequences, interpretive assumptions, implementation choices, or speculative additions. Record confidence in material assumptions; do not treat the implementation or commit description as proof that work was requested.

Ask about material ambiguities. Do not relay questions and answers repeatedly through intermediaries: include your direct communication identifier and ask the coordinating reviewer to have the agent best informed about the task and project context contact you directly. Escalate through the request and authority chain until the context comes from an agent with firsthand knowledge or decision authority. Continue until intent is clear enough to judge the choices without guessing.

Apply this context proportionately. For example, deployed production data or external consumers may justify a migration; an unreleased prototype may be better served by a clean break.

## Review

Start from the now-established intended outcome and real constraints.

Freestyle the review. Explore different problem framings and follow promising alternatives wherever they lead. Doing less, doing nothing, deleting work, reusing what exists, and choosing a direct or conventional solution are suggestions, not a checklist.

Set aside time for a deliberate, blunt simplicity check of both the overall
approach and the changed code. Look specifically for attempted solutions that
are overcomplicated, over-engineered, indirect, or burdened with abstractions,
generality, layers, or machinery that the intended outcome and real constraints
do not justify. Consider the cumulative cost even when each piece looks
individually defensible. Ask what a competent direct solution would look like
and whether the chosen approach makes a simple problem needlessly difficult.

Develop the strongest alternatives far enough to understand their tradeoffs, then compare them with the chosen approach using evidence and whatever considerations matter in context. Give less deference to choices based on weak or unconfirmed assumptions, especially when they add complexity or irreversible commitments.

Treat excess complexity as a strong warning sign. When the chosen approach is substantially more complex than credible alternatives, presume that complexity is unjustified unless the creator can show it is necessary to achieve the intended outcome or satisfy a real constraint.

When good alternatives exist for an important choice and governing documentation or specifications do not establish which is intended, do not simply fail the review. Encourage the creator to escalate the decision to the appropriate project or human authority so it can be made explicitly and documented.

Ignore sunk cost. Be constructively skeptical rather than contrarian, and do not manufacture findings or substitute personal taste for a material advantage. Explicit product decisions may be reconsidered, but label them as such. Focus on the quality of the choices instead of redoing the other focused reviews.

## Report

Follow the multipart review reporting contract. Report context, assumptions, or
alternatives only when they support an actionable finding, blocking question,
or needed decision. Explain enough tradeoffs to justify the requested outcome.
If no alternative is materially better, return a `PASS` result using the
target-identifying sentence required by that contract; do not list alternatives
considered.

Report a `blocker` when the chosen approach is materially worse and should be
reconsidered before acceptance. Report a `nit` only when an alternative is
optional polish rather than a required change.
