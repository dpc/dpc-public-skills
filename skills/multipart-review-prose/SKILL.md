---
name: multipart-review-prose
description: Use to review human-facing prose in READMEs, articles, web content, copy, or standalone documentation; this excludes in-code documentation.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Adapted from Hardik Pandya's MIT-licensed Stop Slop. The adjacent provenance document records the source revision and adaptation notes; LICENSE contains the copyright and permission notice.
  The upstream core rules, quick checks, scoring dimensions, and three-reference structure are retained and extended as review diagnostics rather than editing commands. Context-sensitive exceptions avoid changing factual meaning or turning stylistic preferences into mandatory grammar bans.
  Skills owns instruction behavior; Prose may review human-facing explanatory passages in the same resources, without changing their contracts.
---

# Prose Review

Before starting, read the `multipart-review-common` skill.

Review human-facing prose for filler, formulaic structures, and needless distance
from the reader. Do not infer authorship from style or promise to evade AI
detectors. Report problems; do not edit files or produce whole-file rewrites.

## Scope

Apply whenever a change creates or modifies prose meant for people: READMEs,
blog articles, web page content, copy, and standalone documentation. Use paths
for initial selection, then confirm the relevant prose in the diff. In mixed
templates or content files, review only the human-facing passages.

Exclude in-code documentation, comments, docstrings, code examples,
machine-readable data, and verbatim quotations or license
text. Agent instructions belong to Skills review; human-facing explanations
within skill resources can receive Prose review under a distinct boundary.

For modifications, review changed passages and their containing sentence,
paragraph, list, or section only as needed to assess structure and flow. Reading
context is not permission to request edits throughout that context. Suggest
changes to untouched text only when necessary to keep the modified passage
consistent, and explain that dependency. Leave unrelated existing wording
alone. A new prose file makes all its prose eligible; review an existing whole
file only when the requester explicitly asks.

## Method

1. Identify the eligible passages and their smallest useful containing
   structures. Preserve the intended audience, voice, meaning, and technical
   precision.
2. Apply the core rules and quick checks below. Read
   [references/phrases.md](references/phrases.md) for phrase candidates and
   [references/structures.md](references/structures.md) for structural candidates.
   Consult [references/examples.md](references/examples.md) when a transformation
   needs clarification.
3. Score the scoped prose to identify weak areas, then report concrete findings.
   Do not turn the score into an automatic verdict.

The reference files include upstream wording, including editing imperatives.
Treat those imperatives as diagnostic questions for findings, never permission
to edit. Their examples illustrate patterns, not replacements to copy.

Apply style rules in context. An adverb may carry a necessary constraint,
passive voice may suit an unknown actor, a software component may be the actual
actor, and a three-item list may have three necessary items. Preserve factual
qualifiers, uncertainty, requirements, quoted material, and established terms.
Do not invent a human actor, replace a precise condition, or discard information
to satisfy a style preference. Flag a pattern only when it causes a concrete
problem in the passage; optional polish is a nit.

## Core rules

1. **Cut filler phrases.** Identify throat-clearing openers, emphasis crutches,
   and adverbs that add no meaning. Use the phrase reference.
2. **Break formulaic structures.** Look for binary contrasts, negative listings,
   dramatic fragmentation, rhetorical setups, and false agency. Use the
   structure reference.
3. **Use active voice.** Prefer a clear actor doing something. Flag passive
   constructions that hide responsibility and inanimate subjects assigned
   human actions.
4. **Be specific.** Identify vague declaratives such as “The reasons are
   structural” and lazy extremes such as “every,” “always,” and “never.”
   Ask for the specific fact rather than a claim of importance.
   Describe behavior rather than a chain of identifiers; use symbols when they
   help explain or locate the implementation. For fixes, lead with the observable
   symptom.
5. **Put the reader in the room.** Prefer concrete situations over
   narrator-from-a-distance generalities. Use “you” when it fits the audience.
6. **Vary rhythm.** Check sentence lengths, repetitive three-item lists,
   paragraph endings, and habitual em dashes.
   Check the relationship between joined clauses as well as the punctuation
   that joins them.
7. **Trust readers.** Prefer direct facts over softening, justification, and
   hand-holding that the audience does not need.
8. **Cut quotables.** Flag manufactured profundity or pull-quote phrasing that
   substitutes for substance.
   Prefer literal descriptions when decorative metaphors obscure meaning.
9. **Remove production narration.** Flag accounts of the writing session,
   assurances that the writer followed instructions, and comparisons with drafts
   the reader never saw. Keep rationale, evidence, and context the reader needs.

## Quick checks

Within the scoped passages, look for:

- Adverbs used as filler, intensifiers, or unsupported certainty.
- Passive voice that obscures the actor.
- Inanimate things doing human actions without naming who acted.
- Wh-word sentence starters used as a repeated rhetorical setup.
- “Here's what/this/that” throat-clearing.
- “Not X, it's Y” contrasts that could state Y without losing meaning.
- Three consecutive sentences with the same length or cadence.
- Repeated punchy one-line paragraph endings.
- Em dashes used as a habitual substitute for sentence structure.
- Vague declaratives that fail to name the implication or constraint.
- Narrator-from-a-distance observations where a concrete scene would help.
- Meta-joiners such as “The rest of this essay…” that announce rather than
  advance the content.

## Scoring

Rate each dimension from 1 to 10 for the scoped prose:

| Dimension | Question |
|-----------|----------|
| Directness | Statements or announcements? |
| Rhythm | Varied or metronomic? |
| Trust | Respects reader intelligence? |
| Authenticity | Sounds human rather than formulaic? |
| Density | Anything cuttable without losing meaning? |

A total below 35/50 prompts closer inspection for revision-worthy passages.
Support any requested revision with specific findings. For fragments too small
to assess a dimension, leave it unscored and do not apply the total threshold.
Keep scores internal unless they explain an actionable finding.

## Findings

Follow the multipart reporting contract. When findings are few, list all of
them. For each finding, identify:

- the file and exact passage or containing part, using line ranges or headings;
- the violated core rule or named reference pattern;
- the concrete problem and requested outcome;
- why any proposed change outside the diff is necessary for consistency.

When the volume grows large, such as 10 or more findings or problems across many
paragraphs, report grouped feedback instead of enumerating every instance.
Explain that exhaustive listing would not be useful at this volume. Summarize
the recurring rule violations and affected review scope; optionally list affected
files when there are fewer than 10 paths. Recommend that the requester read
`multipart-review-prose` and delegate applying it as a separate editing task
within the same bounded scope. Keep required fixes distinct from optional polish
so the multipart classification and verdict remain clear; volume alone does not
make a blocker.

For either form of feedback, direct the requester to read this skill and the
relevant reference sections before fixing the problems. Describe a bounded
remedy; do not edit, rewrite passages, or start an editing task yourself.
Delegating edits does not authorize whole-file cleanup or broader scope. Do not
report unrelated pre-existing style issues as a cleanup list.
