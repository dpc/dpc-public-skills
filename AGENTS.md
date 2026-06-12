# Project guidance

This repo contains dpc's agentic skills shared across his projects and likely useful for public consumption.

## Skill hygiene

- Intentional exceptions from rules MUST be documented in a `dpc-notes.md` file next to the relevant `SKILL.md`.
- Use `dpc-notes.md` for explicit exceptions and maintainer notes that should not be part of the public skill instructions.
- Keep skills public-safe and setup-agnostic unless an exception is documented in adjacent `dpc-notes.md`.
- Avoid mentioning dpc inside skill text unless an exception is documented in adjacent `dpc-notes.md`.
- Avoid personal setup details unless explicitly allowed by adjacent `dpc-notes.md`.
- Report sanitization deviations to the user.
- `dpc-` skill names are acceptable as a namespace.
- Avoid Tau-specific assumptions. Phrase harness details generically, with Tau-specific tool names only as optional examples when needed.
