---
name: dpc-rust-general-multipart-review
description: Coordinate a complete multi-part Rust review by delegating architecture, judgment, maintainability, style, and reliability sub-reviews. Use when asked for a general, holistic, or complete Rust code review.
user-invocable: true
---

# Rust General Multi-Part Review

## Goal

Ensure a holistic Rust review is completed reliably and efficiently by coordinating five focused sub-reviews:

- architecture review
- judgment review
- maintainability review
- style review
- reliability review

The review target might be new code changes, existing code, a project, a module, a file, or something else Rust-related.

## Coordinating reviewer

If you were not assigned a specific review category, you are the coordinating reviewer.

You must not review the code yourself. Always delegate review work to the relevant focused review agents, including follow-up questions, re-review requests, and re-checks after fixes.

Start 5 review agents and assign exactly one category to each:

- architecture
- judgment
- maintainability
- style
- reliability

Tell each review agent:

- which category it owns,
- that you are the coordinating reviewer,
- that it should send you updates, questions, blockers, and results,
- all context relevant to its category that you received from the requester,
- to load and follow the matching skill listed under **Focused review agent**.

Keep the original requester informed, but consolidate partial review results to minimize back-and-forth. Coordinate, route messages, and aggregate responses as needed. The requester might ask for re-reviews or send follow-up information, questions, or clarifications.

When focused reviewers from an earlier review round are still available, reuse them instead of starting new agents. Keeping the same reviewer for each category preserves context and avoids duplicated work.

The goal is for the reviewed work to pass all 5 focused reviews, all problems to be addressed, and all focused review agents to approve the change.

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
