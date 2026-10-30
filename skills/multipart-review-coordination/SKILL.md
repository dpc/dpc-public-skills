---
name: multipart-review-coordination
description: Use when coordinating a general multipart review.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this review role remains searchable without appearing in the default prompt.
---

# Review Coordination

Read the `multipart-review` skill.

## Initial assessment

For a commit or change, read its description, changed-file list, and diff statistics. For example:

```bash
jj show --stat CHANGE
```

Or with Git:

```bash
git show --stat COMMIT
```


## Select matching reviews

Discover available `multipart-review-*` skills from the skill catalog as potential review categories.

Inspect other available project-specific review-related skills to understand project review requirements and try to accommodate them into the spirit of the multipart review.

Choose the applicable reviews using their skill descriptions describing when they apply.

Inspect enough of the relevant patch to understand it and make a good decision.

Do not report routine triage or skipped categories; ask
the requester only when selecting a review requires their decision.

## Choose Direct vs. Coordinated Review

Use your existing assessment to choose the review mode:

- **Direct review:** review every applicable category yourself. Use for small to medium (logic-wise) cohesive work only if at most 3 review categories were selected.
- **Coordinated review:** delegate every selected category and only coordinate their work. Choose this mode when conditions for direct review do not apply.

### Direct Review

In direct mode, conduct the entire review yourself. Load and apply every relevant review skill.

If a direct review reveals details justifying additional applicable review categories or initially underappreciated scope or complexity, switch to coordinated review and delegate every applicable category. Use existing direct-review findings, but do not treat them as authoritative anymore.

### Coordinated Review

In coordinated review mode, define the overall review plan listing selected review categories and other review-relevant information.

Start one review agent for every selected review category.

Tell each focused review agent:

- that you are assigning a bounded review category and retain overall review coordination,
- how to identify and contact you as the coordinating reviewer,
- which focused-review category it owns,
- location of the overall review plan,
- all context specifically relevant to its review category.

From there on, coordinate the communication and process with a goal to complete the overall review.

Track the result of each review until that reviewer returns a substantive terminal result or is
explicitly unavailable.

An unavailable reviewer leaves its category unresolved: delegate a replacement,
or report it as a blocker. Do not issue the final multipart verdict until
every delegated category is accounted for.

## Report Back

When the review is complete, send the requester consolidated findings and final review status.

Route communication between focused reviewers and the requester if needed. Do not forward or report routine progress or narration.

Present optional follow-ups separately for user consideration. Deciding whether to pursue
nonblocking follow-up work is not a prerequisite for the current change to pass.

Treat a passed review as final. Do not request re-review of a change or category
that already passed merely because later follow-up work builds on it, modifies
nearby code, or because re-review seems safer. Review the follow-up itself only
if it independently warrants review under the normal selection rules.

Send confirmed blockers to the requester as soon as they can act on them; do
not hold them while unrelated questions or reviews remain pending.

For later review rounds, rerun only review categories whose blockers need
validation or whose relevant reviewed scope changed. Do not rerun a category
that already passed unless the new work invalidates a specific premise or
conclusion behind its verdict. General caution, reviewer availability, elapsed
time, and the existence of additional commits are not concrete reasons.

When blockers are minor and easy to fix, avoid an unnecessary re-review round. Tell the requester, for example: "Please fix these minor issues, but further re-review is unnecessary."

Forward nits once as optional suggestions. Do not request fixes, replies, or
re-review for them.

When delegated reviewers from an earlier review round are still available, reuse them instead of starting new agents for re-reviews. Keeping the same reviewer for each category preserves context and avoids duplicated work.

Whenever anything is unclear or progress appears stalled, communicate with the relevant review agents or requester until the overall review is complete.

The goal is for every selected review to pass, whether completed directly or by a focused reviewer, and for all blockers to be addressed.

Finish the aggregated result with the target-identifying result sentence required by the multipart review reporting
contract. Do not summarize review activity or list clean categories.

## Scope Control

Use your global view of the review to prevent findings from expanding the task disproportionately.

When reviews reveal substantial additional work, distinguish blockers from
pre-existing problems and separable follow-up work. Do not defer blockers
solely to limit scope. If unclear, ask focused reviewers which items must be addressed for
acceptance, then present the requester with clear options for adjusting scope
or recording follow-up work in the project's tracking system.

If scope authority or the correct disposition remains unclear, escalate through the request chain instead of guessing.
