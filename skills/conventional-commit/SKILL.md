---
name: conventional-commit
description: "Create or refine Conventional Commit messages. Use when writing commit messages or updating commit descriptions."
user-invocable: true
---

# Conventional Commits

## Related Skills

- `jujutsu` - Instructions for handling Jujutsu version control system.

## Commit Messages

Create or refine commit messages in Conventional Commits style.

## Subject Format

`<type>(<scope>): <summary>`

Rules:
- `type` is required: `feat`, `fix`, `docs`, `refactor`, `chore`, `test`, `perf`
- `scope` is optional and should be a short area name like `ci`, `api`, `db`, `ui`, `server`, `client`, or a module name.
- `summary` is required: imperative, specific, no trailing period, max 72 chars

Examples:
- `fix(ci): skip Discord alerts for merge queue failures`
- `feat(wallet): add change output selection`
- `docs(api): clarify gateway auth flow`

## Body

Optional, but a good practice. Use a blank line after the subject.

Do not add:

- breaking-change markers or footers
- sign-offs
- push operations

Succinctly, but informatively describe the changes. Consider answering "Why?" and "How?"
before answering "What?".

## Guidance

- Match the type to the intent of the change, not the subsystem name.
- Prefer the smallest accurate scope.
- Consider checking history of affected files (e.g. `jj log <paths...>`) as help.
- If a body is needed, keep it short and explain why, not just what.
