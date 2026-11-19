---
name: multipart-review-coordination
description: Use when coordinating a general multipart review.
advertise: false
user-invocable: true
editor-notes: The advertise flag is intentionally Tau-specific so this review role remains searchable without appearing in the default prompt.
---

# Review Coordination

Read the `multipart-review-common` skill.

## Initial Assessment

For a commit or change, read its description, changed-file list, and diff
statistics. For example:

```bash
jj show --stat CHANGE
```

Or with Git:

```bash
git show --stat COMMIT
```

## Select Matching Reviews

1. List all available skills whose names start with `multipart-review-`,
   including project extensions, with their catalog descriptions. For example,
   search for `multipart-review` and filter by name. If a lookup opens one skill
   or returns a partial list, try a broader search such as `multipart`. If you
   still cannot list the available categories, report that as a blocker rather
   than substituting the standard list in `multipart-review-common`.
2. Inspect enough of the review target to apply each focused skill's description.
   For each one, decide whether its usage criteria match, including any exclusions.
   Exclude `multipart-review-common` (shared instructions) and
   `multipart-review-coordination` (your role) from the focused categories.
3. Select **every** matching category before choosing the review mode. Categories
   can overlap. The three-category limit determines whether you may review
   directly; it is not a limit on coverage.

Inspect other available project-specific review skills to understand the
project's review requirements. Try to accommodate those requirements within the
multipart review process.

Do not report routine triage or skipped categories; ask the requester only when
selecting a review requires their decision.

## Choose Direct vs. Coordinated Review

Use your existing assessment to choose the review mode:

- **Direct review:** review every applicable category yourself. Use this mode for
  work with a small, cohesive logical scope, and only if you selected at most
  3 review categories.
- **Coordinated review:** when the conditions for direct review do not apply,
  delegate every selected category and limit your role to coordination.

### Direct Review

In direct mode, conduct the entire review yourself. Load and apply every relevant
review skill.

If you discover additional applicable review categories or greater scope or
complexity during a direct review, switch to coordinated review and delegate
every applicable category. Use existing direct-review findings, but no longer
treat them as authoritative.

### Coordinated Review

In coordinated mode, define the overall review plan, listing selected review
categories and other review-relevant information.

Start one review agent for every selected review category.

Tell each focused review agent:

- that you are the coordinating reviewer,
- which focused-review category it owns,
- where to find the overall review plan,
- all context specifically relevant to its review category.

From then on, coordinate communication and the process to complete the overall
review.

Track each review until the reviewer returns a substantive final result or is
explicitly unavailable.

An unavailable reviewer leaves its category unresolved: delegate a replacement,
or report it as a blocker. Do not issue the final multipart verdict until
every delegated category is accounted for.

## Report Back

When the review is complete, send the requester consolidated findings and the
final review status.

Route communication between focused reviewers and the requester if needed. Do
not forward or report routine progress or narration.

Present optional follow-ups separately for user consideration. Deciding whether
to pursue nonblocking follow-up work is not a prerequisite for the current change
to pass.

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

When blockers are minor and easy to fix, avoid an unnecessary re-review round.
Tell the requester, for example: "Please fix these minor issues, but further
re-review is unnecessary."

Forward nits once as optional suggestions. Do not request fixes, replies, or
re-review for them.

When delegated reviewers from an earlier review round are still available, reuse
them instead of starting new agents for re-reviews. Keeping the same reviewer for
each category preserves context and avoids duplicated work.

Whenever anything is unclear or progress appears stalled, communicate with the
relevant review agents or requester until the overall review is complete.

Aim to resolve all blockers and obtain a pass for every selected review, whether
you conduct it yourself or delegate it to a focused reviewer.

Finish the aggregated result with the target-identifying result sentence required
by the multipart review reporting contract. Do not summarize review activity or
list clean categories.

## Scope Control

Use your global view of the review to prevent findings from expanding the task
disproportionately.

When reviews reveal substantial additional work, distinguish blockers from
pre-existing problems and separable follow-up work. Do not defer blockers
solely to limit scope. If unclear, ask focused reviewers which items must be
addressed for acceptance, then present the requester with clear options for
adjusting scope or recording follow-up work in the project's tracking system.

If scope authority or the correct disposition remains unclear, escalate through
the request chain instead of guessing.
