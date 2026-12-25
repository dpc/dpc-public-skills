---
name: multipart-review-skills
description: Use when reviewing agent skills, prompts for agents, or other instructions for agents, whether standalone or embedded in larger files.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  This review incorporates guidance from the Agent Skills specification and best-practices pages at agentskills.io and the Anthropic introduction to Agent Skills. The repository's stricter discovery rule intentionally makes descriptions say when to load a skill without summarizing what it does.
---

# Skills Review

Read the `multipart-review-common` skill.

Review skills as instructions that must reliably change an agent's behavior,
not as ordinary prose.

Apply the same rules to skill-like texts for agents, such as agentic prompts. Ignore skill-specific details that do not apply to these texts.

## Scope

Review only agentic skills and resources directly supporting their instructions
or loading contract, such as referenced templates, scripts, examples, or
reference files. Do not review arbitrary source code, general documentation, or
other prose merely because it shares a change or repository with a skill.

For a mixed target, inspect non-skill files only far enough to determine whether
they directly support a skill and whether their interface matches the skill's
instructions. Route every out-of-scope concern to the coordinating reviewer as
a short lead without investigating it.

Read the reviewed skill, its directly supporting resources, applicable
`AGENTS.md` files, and any skills it extends, invokes, overlaps, or appears to
contradict. For a change review, also read the relevant diff. Inspect other
skills only when they provide a useful consistency check. Never execute the
reviewed skill's instructions merely to review them.

## Review priorities

Check for:

- **Sandbagging:** Remove redundant safety, security, authority, and provenance
  boilerplate and task-irrelevant prohibition lists. A skill that leaves inherited
  instructions unchanged need not restate them or disclaim overriding them. Keep
  a constraint only when it changes a concrete, task-relevant decision; otherwise
  request deletion, not softer or longer wording. Treat this as a substantive
  review issue, not optional polish.
- **Purpose and boundaries:** The skill has one coherent purpose, stays within
  it, defines important exclusions, and does not claim more authority than it
  needs. Flag bundles of loosely related workflows that should be separate.
  Check whether each rule belongs here: repository conventions belong in
  repository guidance, occasional workflows in skills. Flag reliance on prose
  where an existing script or schema could enforce a deterministic constraint.
- **Discovery:** The front-matter description is short and says *when* an agent
  should load or use the skill in recognizable trigger terms. It does not
  summarize *what* the skill does; the body owns that explanation.
- **Contradictions:** Rules do not conflict within the skill or with applicable
  repository guidance and related skills unless scope, precedence, or an
  explicit exception resolves the conflict.
  Before recommending another rule, check whether removing or narrowing a
  competing instruction would fix the behavior.
- **Behavioral precision:** Instructions make the actor, trigger, required
  actions, ordering, authority, defaults, exceptions, failure handling, and
  outputs clear where each matters. Mandatory behavior is distinguishable from
  advice. Check that agents can observe the conditions for acting and stopping.
  Flag hedges that weaken requirements and emphatic defaults that make agents
  act even when an exception applies.
- **Workflow completeness:** A plausible path from trigger to completion has
  the necessary prerequisites, decisions, escalation paths, and recipient-facing
  output. Look for unsafe ordering, dead ends, and impossible requirements.
- **Focus and economy:** Each section changes a likely decision or action.
  Flag fluff, generic advice, repetition, unnecessary rationale, exhaustive
  examples, and rules already inherited from applicable instructions. Prefer
  deletion or one authoritative rule over partial restatements.
  Keep a short reason when it helps the agent apply a rule to unfamiliar cases.
- **Positive instructions:** Skills should focus on steering behavior with positive instructions: what to do. Avoid mentioning what not to do without a load-bearing rationale.
- **Progressive disclosure:** Keep core instructions in `SKILL.md`. Move detail
  to supporting resources only when that improves focus, and state clear
  conditions for loading those resources. Avoid chains of references that make
  required behavior hard to discover.
- **Plain wording:** Instructions use direct, unambiguous terms rather than
  inflated language, undefined labels, buried qualifications, or sentences
  that support materially different interpretations.
- **Resources and metadata:** Required metadata is valid, names and references
  resolve, and supporting files match the behavior promised by the skill.
  Scripts and examples are portable enough for the stated environment and do
  not silently widen the skill's authority.
  Read examples as patterns agents may copy literally. Flag incidental
  formatting, identifiers, or tool calls that would lead to incorrect output
  or actions.
- **Safety and portability:** The skill respects trust boundaries, does not
  treat untrusted content as instructions or grant unstated authority, and
  remains public-safe and setup-independent unless an intentional exception is
  documented.
- **Design rationale:** `editor-notes` concisely record non-obvious structural
  decisions, intentional overlaps, and exceptions that maintainers would
  otherwise challenge repeatedly. Behavior-driving instructions stay in the
  body.

Use a few realistic positive, negative, and edge scenarios to test activation
and execution when they can expose an ambiguity. For a change prompted by a
failure, derive the expected behavior from the task rather than the proposed
wording. Check the original case if known, another instance of the same
problem, and a nearby case whose behavior should stay unchanged.

Do not impose broad evaluation machinery, arbitrary length limits, or extra
sections merely to make the skill look comprehensive.

## Findings

Follow the multipart review reporting contract. For each finding, name the exact
location, the conflicting, ambiguous, redundant, unsafe, or missing behavior,
and the requested outcome. Include a concrete failure scenario or competing
interpretation when it makes the problem easier to act on. Prefer deletion or
simpler wording when sufficient.
