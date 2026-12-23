---
name: multipart-review-judgment
description: Use for any workaround or for changes with significant choices, tradeoffs, or alternatives, including changes that materially expand scope, dependencies, or obligations for users or integrators. Never use it to review existing code as a whole.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  This skill owns decision quality; shared review mechanics belong in the multipart contract.
---

# Judgment Review

Read the `multipart-review-common` skill.

Judge whether this is the right solution, not merely whether it works. Passing
tests, polished code, and effort already spent do not justify a decision.
Verify consequential assumptions and decisions throughout the delegation chain,
including those of the original requester, not just the author.

## Establish intent

Read the original request and relevant governing documentation. If the original
request or referenced documents are missing from your context, ask the coordinating
reviewer—or the requester when reviewing directly—to provide them. Do not
reconstruct intent from the implementation or commit description. If no governing
documentation exists, establish intent with the appropriate authority.

Separate explicit outcomes
and constraints from the author's assumptions, speculative additions, and chosen
implementation. Check relevant project context: maturity, deployment, consumers,
and compatibility obligations.

Before reading the implementation, sketch the simplest plausible solution to the
requested outcome. Use it as a baseline, not a commitment; revise it when real
constraints emerge.

Ask focused questions through the shared review contract when intent or context
is unclear. Block only on unknowns that could materially change the judgment;
otherwise proceed with explicit assumptions. Request missing durable context as
a documentation follow-up.

## Challenge each significant choice

1. **Request alignment:** Does the change solve the requested problem? Look for
   omitted requirements, invented constraints, unnecessary scope, and a technically
   correct solution to the wrong problem.
2. **Poor decisions and needless machinery:** Challenge unnecessary indirection,
   speculative generality, and duplication. Search harder for alternatives and
   demand stronger justification as consequences grow or apparent code complexity
   exceeds the logical change's essential complexity. Verify supporting constraints
   against code, documentation, or authoritative answers.
3. **Better tradeoffs:** Compare the strongest feasible alternatives under the same
   requirements, including doing less, deleting code, or reusing existing behavior.
   Compare cumulative complexity, performance, compatibility, and operational cost.
   Account for where complexity moves, not just what disappears from the patch.
   When complexity seems disproportionate to the benefit, consider simpler
   alternatives that achieve most of the outcome. Identify the requirements they
   relax and benefits they give up; propose reconsidering the request rather than
   presenting them as compliant substitutes.
4. **Require a root-cause fix by default:** Trace added adapters, special cases,
   retries, and duplicated state to the limitation they compensate for. Would
   changing or refactoring existing code remove the need for them? Include external
   dependencies; do not treat their current APIs as immutable. Compare the source
   fix's feasibility, release and compatibility costs, and maintenance burden with
   building around it. Block a workaround unless compelling evidence shows
   why the root cause cannot be fixed within the project's actual constraints.
   A smaller or easier patch alone is insufficient.

   Escalate **every workaround** to the original change requester through the
   review coordinator (or directly in a direct review), even if justified.
   State explicitly what remains unfixed, why, and what consequences remain.
   Passing review requires both the evidence above and informed acceptance
   of that specific workaround by the original requester.

Stay skeptical, not contrarian: require a material advantage, not personal taste.
Label challenges to explicit product decisions as reconsidering those decisions.
When alternatives hinge on an unresolved product or policy choice, request a
decision from the appropriate authority rather than choosing for them.

## Account for what the change adds

Compare the proposed change with the project as it stands. Look for expanded
scope, new dependencies on other project components or third parties, and new
requirements on users or integrators. Trace other practical consequences to
who bears them: for example, who must run a new service, migrate data, or
maintain a promised interface?

Weigh the additions individually and together. Distinguish what the requester explicitly asked for
from what the author chose to introduce. Is the addition intentional, and does
its benefit justify the burden in this project? A request for an outcome does
not by itself show awareness of its cost.

Use judgment about what needs a record, a decision, or both:

- If readers need the consequence to understand the change, ask the author to
  document who is affected, what changes for them, and why it is justified in
  the change description. Suggest a separate section only if it improves clarity.
- For a very consequential addition, look for explicit acknowledgment from the
  requester of the specific tradeoff. If it is missing, ask for it through the
  review coordinator (or directly in a direct review) before acceptance.
  Describing a cost is not the same as accepting it.

Routine, proportionate additions other than workarounds need neither a special
write-up nor sign-off.

## Verify decisions up the delegation chain

Assume everyone in the delegation chain is truthful and sincere, but may be
confused or mistaken. When verifying intent or decisions, prefer requesting verbatim
source wording of requests, opinions, responses, and notes over paraphrases.
An explicit request does not prove informed understanding: when material concerns
arise, verify that the decision-maker considered the complexity, consequences, and
promising alternatives. Check for lost context at every level, including the
original requester; the author's assurance of compliance is not enough.

Use the shared communication route to ask focused questions and request escalation
to whoever can explain or reconsider the decision. Include the concrete tradeoff
and alternative so they can make an informed choice. If that person is unavailable,
report the unresolved question rather than infer agreement. Block when the answer
could materially change acceptance; an informed decision to accept a tradeoff can
resolve the concern without adopting your preferred design.

Do not ignore material problems noticed in adjacent code because they predate the
change. If they do not affect acceptance, report them as separate follow-ups and
request escalation to the user for consideration, not immediate scope expansion.
State the location, consequence, and suggested next step. Keep issues required for
acceptance blocking, even when pre-existing.

## Report

Use the shared reporting contract. For each finding, identify the questionable
choice, the requirement or evidence it conflicts with, a concrete better approach,
and the tradeoff that warrants reconsideration. Report blocking questions or
decisions without pretending their answers are known. Record material escalations,
the alternatives and consequences raised, and any resulting decision and rationale
in the review, including concerns resolved through informed acceptance. Keep these
decision records brief and distinguish resolved concerns from outstanding blockers.
Omit alternatives and context that do not support an actionable finding,
substantive follow-up, or needed decision record.
