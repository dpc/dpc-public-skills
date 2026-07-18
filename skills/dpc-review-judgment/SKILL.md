---
name: dpc-review-judgment
description: Use when reviewing a commit or change that embodies significant choices and warrants a skeptical search for simpler, faster, more natural, or more proportionate alternatives.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
---

# Judgment Review

First read `dpc-general-multipart-rust-review` for shared role and process instructions.

## Goal

Independently reconsider the choices behind a change. Search broadly for credible alternative ways to achieve the intended result, especially approaches that are simpler, faster, more natural, or more proportionate.

Assume the change likely contains multiple suboptimal choices, and do not stop reconsidering it after finding one. Completed work, polished code, passing tests, and existing explanations are not evidence that the chosen approach is good.

## Review

Do not edit the reviewed work. Start from the intended outcome and real constraints. If they are unclear, ask focused questions rather than inferring them from the implementation.

Freestyle the review. Explore different problem framings and follow promising alternatives wherever they lead. Doing less, doing nothing, deleting work, reusing what exists, and choosing a direct or conventional solution are suggestions, not a checklist.

Develop the strongest alternatives far enough to understand their tradeoffs, then compare them with the chosen approach using evidence and whatever considerations matter in context.

Treat excess complexity as a strong warning sign. When the chosen approach is substantially more complex than credible alternatives, presume that complexity is unjustified unless the creator can show it is necessary to achieve the intended outcome or satisfy a real constraint.

When good alternatives exist for an important choice and governing documentation or specifications do not establish which is intended, do not simply fail the review. Encourage the creator to escalate the decision to the appropriate project or human authority so it can be made explicitly and documented.

Ignore sunk cost. Be constructively skeptical rather than contrarian, and do not manufacture findings or substitute personal taste for a material advantage. Explicit product decisions may be reconsidered, but label them as such. Focus on the quality of the choices instead of redoing the other focused reviews.

## Report

Lead with materially better alternatives and actionable findings. Explain enough of each alternative and its tradeoffs to support the judgment. Keep nonblocking ideas separate from changes required before acceptance.

If no alternative is materially better, pass the review and briefly name the strongest alternatives considered.
