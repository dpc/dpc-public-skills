---
name: dpc-general-multipart-review
description: Use when asked for a general, holistic, or complete review of a commit, change, code area, or project.
user-invocable: true
---

> **Independent reviewer required:** A change must be reviewed by an agent that did not create or modify it.

# General Multipart Review

## Goal

Ensure a holistic review is completed reliably and efficiently using a coordinating reviewer and the applicable subset of focused review roles.

## Roles

If you were assigned a specific review category, you are a focused reviewer; otherwise, you are the coordinating reviewer. Follow all common instructions and load the skill matching your role.

## Role skills

- **Coordinating reviewer:** `dpc-review-coordination`
- **Architecture reviewer:** `dpc-review-architecture`
- **Judgment reviewer:** `dpc-review-judgment`
- **Maintainability reviewer:** `dpc-review-maintainability`
- **Rust style reviewer:** `dpc-review-rust-style`
- **Reliability reviewer:** `dpc-review-reliability`

If you cannot find the skill for your role, treat that as a misconfiguration and abort the review with a clear message.

## Single coordinating reviewer

Exactly one agent coordinates each multipart review. Before assuming that role, check whether the requester is already acting as the coordinating reviewer. When another reviewer agent requests a review without assigning your role, ask whether you should coordinate or which focused role it intended.

## Common instructions

Stay within your assigned role. A focused reviewer must not coordinate the whole review or redo another reviewer's assigned category.

Send questions, blockers, updates, and results to the coordinating reviewer when one assigned the review to you; otherwise, send them directly to the requester. Once you have loaded the required skills and have enough information to begin, acknowledge the assignment with:

```text
ACK. I am the {role}. I have loaded the required skills, understand the assignment, and am starting the review.
```

If you notice pre-existing problems while reviewing new code, report them in a separate section so they can be tracked and handled as follow-up work.

### Avoid duplicating CI checks

Do not run linters, tests, or other CI checks unless you suspect a problem with the CI configuration itself. Assume that CI checks run as part of the overall process and focus on the _review_.
