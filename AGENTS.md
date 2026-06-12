# Project guidance

This repo contains dpc's agentic skills shared across his projects and likely useful for public consumption.

## Skill hygiene

- Intentional exceptions from rules MUST be documented with HTML or YAML comments.
- Keep skills public-safe and setup-agnostic.
- Avoid mentioning dpc inside skill text.
- Avoid personal setup details unless explicitly allowed.
- Report sanitization deviations to the user.
- `dpc-` skill names are acceptable as a namespace.
- Avoid Tau-specific assumptions. Phrase harness details as optional hints, e.g. "message agent X (`message` tool in Tau)".
