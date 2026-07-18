---
name: dpc-rust-general-multipart-review
description: Coordinate an adaptive multi-part Rust review by triaging and selectively delegating architecture, judgment, maintainability, style, and reliability reviews. Use when asked for a general, holistic, or complete Rust code review.
user-invocable: true
---

# Rust General Multi-Part Review

## Goal

Ensure a holistic Rust review is completed reliably and efficiently by selecting from five focused reviews:

- architecture review
- judgment review
- maintainability review
- style review
- reliability review

The review target might be new code changes, existing code, a project, a module, a file, or something else Rust-related.

## Coordinating reviewer

If you were not assigned a specific review category, you are the coordinating reviewer.

### Initial triage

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

### Select reviews

Choose only the reviews the target needs:

- **Architecture:** for a change, only when it makes or is reasonably likely to make architectural changes. For existing code, only when the requested scope calls for architectural assessment.
- **Judgment:** only for commits or changes that embody significant choices. Skip it for mechanical, trivial, or choice-free changes, and never use it to review existing code as a whole.
- **Maintainability:** when non-trivial code, tests, or documentation could affect understandability, testing quality, documentation synchronization, or future changeability.
- **Style:** for a change, only when Rust files change substantially. Skip it when Rust code is untouched or changes are trivial. For existing code, use it only when the requested scope includes substantial Rust code.
- **Reliability:** for a change, when behavior, runtime operation, trust boundaries, failure modes, concurrency, resources, persistence, dependencies, or other production risks could change materially. For existing code, when the requested scope calls for a production reliability or security assessment.

The description and stats are evidence, not guarantees. If they leave a potentially significant category uncertain, delegate that review instead of silently assuming it is unnecessary.

State which reviews you selected, which you skipped, and why. Invite the requester to correct the triage and request any skipped review they believe is necessary.

### Direct review of small changes

After reading a patch smaller than 100 changed lines, you may review some or all applicable areas yourself when the change is small and clearly straightforward, such as a mechanical edit, typo, or trivial fix. Do not start sub-agents merely to rubber-stamp such a change.

Size alone does not make a change straightforward. Delegate any category that involves meaningful risk, ambiguity, or specialized judgment.

### Delegation

Start one review agent for each selected category you are not reviewing directly. Assign exactly one category to each agent.

Tell each review agent:

- which category it owns,
- that you are the coordinating reviewer,
- that it should send you updates, questions, blockers, and results,
- all context relevant to its category that you received from the requester,
- to load and follow the matching skill listed under **Focused review agent**.

Keep the original requester informed, but consolidate partial review results to minimize back-and-forth. Coordinate, route messages, and aggregate responses as needed. The requester might ask for re-reviews or send follow-up information, questions, or clarifications.

When focused reviewers from an earlier review round are still available, reuse them instead of starting new agents. Keeping the same reviewer for each category preserves context and avoids duplicated work.

The goal is for every selected review to pass, whether completed directly or by a focused reviewer, and for all reported problems to be addressed.

Whenever anything is unclear or progress appears stalled, communicate with the relevant review agents or requester until the overall review is complete.

## Focused review agent

If you were assigned a specific review category, do not coordinate the whole review.

Search for and load the matching skill for your assigned category, such as:

- `dpc-rust-architecture-review`
- `dpc-judgment-review`
- `dpc-rust-maintainability-review`
- `dpc-rust-style-review`
- `dpc-rust-reliability-review`

Focus only on your assigned category. Do not redo work assigned to other reviewers.

If you cannot find the listed skill for your category, treat that as a misconfiguration and abort the review with a clear message.

After finding the required skill and understanding the assignment, tell the coordinating reviewer:

```text
I ACK that I am the {category} reviewer. I have found all required information and I'm starting the review.
```

If as a side effect of reviewing new code you notice pre-existing problems with the project, report them along with the review itself in a separate section, so they can get reported, tracked and potentially fixed as a follow-up.

## Responsibilities

Reviewers should NOT run linters, tests, or other CI checks unless they suspect a problem with the CI configuration itself. They must assume that CI checks are run as part of the overall process and focus on the _review_.
