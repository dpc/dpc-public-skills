# Project guidance

This repo contains dpc's agentic skills shared across his projects and likely useful for public consumption.

## Skill hygiene

These criteria apply within the requested scope; they do not authorize unrelated changes.

- Each skill's `description` primarily supports discovery: it leads with when an agent should use the skill and recognizable task or context cues. Internal workflow details belong in the skill body unless needed to distinguish the skill.
- Maintainer comments belong in the `editor-notes` front-matter field, near the skill's source but separate from its instructions, using YAML multiline syntax where needed.
- Intentional exceptions from rules require documentation in `editor-notes`.
- Skills are public-safe and setup-agnostic unless an exception is documented in `editor-notes`.
- Mentions of dpc inside skill text require an exception documented in `editor-notes`.
- Personal setup details require explicit permission in `editor-notes`.
- Any sanitization deviations are reported to the user.
- `dpc-` skill names are acceptable as a namespace.
- Harness descriptions use generic terms and avoid Tau-specific assumptions. Tau-specific tool names appear only as optional examples when needed.

## Skill evaluations

When changing multipart review skills, use the [multipart review trials](evals/multipart/README.md) to compare the baseline and candidate skills on relevant cases. The README explains how to run and grade the trials.
