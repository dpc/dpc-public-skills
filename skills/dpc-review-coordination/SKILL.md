---
name: dpc-review-coordination
description: Use when coordinating a general multipart review by triaging the target, selecting focused reviews, delegating work, routing communication, and tracking findings to resolution.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this review role remains searchable without appearing in the default prompt.
---

# Review Coordination

Before starting, read the `dpc-general-multipart-review` skill.

## Initial triage

For a commit or change, first read its description, changed-file list, and diff statistics without reading the patch or changed source. For example:

```bash
jj show --stat CHANGE
```

Or with Git:

```bash
git show --stat COMMIT
```

Use the stated intent, files, and total added plus removed lines to decide which reviews are applicable. If the diff contains fewer than 100 changed lines, you may then read the whole patch to make a better decision. At 100 lines or more, do not inspect the patch or changed source as part of top-level triage; delegate applicable review work.

For reviews of existing code rather than a commit or change, triage from the requested scope and available project context. Judgment review never applies to this kind of review.

## Select reviews

Choose only the reviews the target needs:

- **Architecture:** for a change, only when it makes or is reasonably likely to make architectural changes. For existing code, only when the requested scope calls for architectural assessment.
- **Judgment:** only for commits or changes that embody significant choices. Skip it for mechanical, trivial, or choice-free changes, and never use it to review existing code as a whole.
- **Maintainability:** when non-trivial code, tests, or documentation could affect understandability, testing quality, documentation synchronization, or future changeability.
- **Rust style:** for a change, only when Rust files change substantially. Skip it when Rust code is untouched or changes are trivial. For existing code, use it only when the requested scope includes substantial Rust code.
- **Reliability:** for a change, when behavior, runtime operation, trust boundaries, failure modes, concurrency, resources, persistence, dependencies, or other production risks could change materially. For existing code, when the requested scope calls for a production reliability or security assessment.

The description and stats are evidence, not guarantees. If they leave a potentially significant category uncertain, delegate that review instead of silently assuming it is unnecessary. Do not report routine triage or skipped categories; ask the requester only when selecting a review requires their decision.

## Direct review of small changes

After reading a patch smaller than 100 changed lines, you may review some or all applicable areas yourself when you did not create or modify the reviewed change and it is small and clearly straightforward, such as a mechanical edit, typo, or trivial fix. Do not start sub-agents merely to rubber-stamp such a change.

Size alone does not make a change straightforward. Delegate any category that involves meaningful risk, ambiguity, or specialized judgment.

## Delegation

Start one review agent for each selected category you are not reviewing directly. Assign exactly one category to each agent.

Tell each focused review agent:

- that you are the coordinating reviewer,
- which focused-review category it owns,
- to read `dpc-general-multipart-review` and the focused skill matching its assigned category,
- all context relevant to its category that you received from the requester,
- to send you its acknowledgment, questions, blockers, and results.

## Communication

Send the requester only consolidated actionable findings, blocking questions,
needed decisions, and final status. Route communication between focused
reviewers and the requester without forwarding routine progress or narration.

Request clarification or re-review only when needed.

For a later review round, rerun only categories whose required findings need
validation or whose relevant reviewed scope changed. Do not rerun a category
that already passed unless a concrete reason could make its verdict stale.

When required findings are minor and easy to fix, avoid an unnecessary re-review round. Tell the requester, for example: "Please fix these minor issues, but re-review is unnecessary."

Forward nits once as optional suggestions. Do not request fixes, replies, or
re-review for them.

When focused reviewers from an earlier review round are still available, reuse them instead of starting new agents. Keeping the same reviewer for each category preserves context and avoids duplicated work.

The goal is for every selected review to pass, whether completed directly or by a focused reviewer, and for all findings required before acceptance to be addressed.

Whenever anything is unclear or progress appears stalled, communicate with the relevant review agents or requester until the overall review is complete.

Finish with the target-identifying result sentence required by the multipart
review reporting contract. The result is `PASS` when all selected reviews pass
without required findings, blockers, or outstanding decisions; otherwise it is
`FAIL`. Nits do not affect this status. Do not summarize review activity or list
clean categories.

## Scope control

Use your global view of the review to prevent findings from expanding the task disproportionately.

When reviews reveal substantial additional work, distinguish changes required to make the reviewed work acceptable from pre-existing problems and separable follow-up work. Do not defer blocking findings solely to limit scope. Ask focused reviewers which findings must be addressed immediately, then present the requester with clear options for adjusting scope or recording follow-up work in the project's tracking system.

If scope authority or the correct disposition remains unclear, escalate through the request chain instead of guessing.
