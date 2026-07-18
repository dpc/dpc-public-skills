# Project guidance

This repo contains dpc's agentic skills shared across his projects and likely useful for public consumption.

## Skill hygiene

- Write each skill's `description` primarily for discovery: lead with when an agent should use it and recognizable task or context cues. Keep internal workflow details in the skill body unless they are needed to distinguish the skill.
- Use the `editor-notes` front-matter field for maintainer comments that should stay near a skill's source without being presented as skill instructions. Use YAML multiline syntax when needed.
- Intentional exceptions from rules MUST be documented in `editor-notes`.
- Keep skills public-safe and setup-agnostic unless an exception is documented in `editor-notes`.
- Avoid mentioning dpc inside skill text unless an exception is documented in `editor-notes`.
- Avoid personal setup details unless explicitly allowed by `editor-notes`.
- Report sanitization deviations to the user.
- `dpc-` skill names are acceptable as a namespace.
- Avoid Tau-specific assumptions. Phrase harness details generically, with Tau-specific tool names only as optional examples when needed.
