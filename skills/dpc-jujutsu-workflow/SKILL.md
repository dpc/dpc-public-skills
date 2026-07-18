---
name: dpc-jujutsu-workflow
description: Use before making changes or managing commits in a Jujutsu (`jj`) repository for dpc.
editor-notes: |
  This skill is intentionally dpc-specific. It documents dpc's preferred Jujutsu workflow, so the normal restrictions on personal workflow conventions and mentioning dpc do not apply.
  Keep this exception narrow: dpc-specific wording is acceptable only for the version-control workflow covered by this skill.
---

# Jujutsu (`jj`)

Jujutsu is Git-compatible, but the working directory is always the current commit `@`; there is no staging area. Prefer stable change IDs over commit IDs.

## Preferred workflow: push-out workflow

Make new changes in `@`, then squash or push them out, so `@` is empty and ready for the next task.

- Inspect `jj status` and `jj log -r 'mutable() & ::@'` before changing files.
- If `@` is not the most recent child, or the base is not clearly `master`/`main`, assume history editing or branch work may be in progress. Avoid guessing.
- If `@` already contains unrelated work, finish, describe, split, squash, or move to a new change first. Do not branch-off needlessly. Continue building on top of the prior work, unless the change is broken or there is an explicit reason.
- Choose the parent for the new work. Reuse empty `@` or create one with `jj new PARENT`.
- Before editing files, describe `@` with the planned work, e.g. `jj desc -m "wip(scope): planned work"`.
- Make the changes in `@`.
- When ready, either squash into an existing recent mutable change or replace the initial `wip` message with a final description.
- Run verification, then create a new empty child with `jj new`; `@` should be empty at rest.

Commit complete work without waiting for user approval. Use `wip(scope): ...` for the initial intent and for incomplete work.

## Common commands

Inspect:

```bash
jj status
jj diff
jj log
jj log PATH
jj show --git CHANGE
```

Create or move between changes:

```bash
jj new -m "wip: pending"
jj new -m "wip: pending" PARENT
jj edit CHANGE
jj rebase -r CHANGE -A NEW_PARENT
jj rebase -s ROOT_CHANGE -A NEW_PARENT
```

Refine contents:

```bash
jj desc -m "type(scope): summary"
jj squash -u -k --into CHANGE
jj split -A @- -B @ -m "type(scope): summary" PATH...
jj absorb
```

Track, restore, abandon:

```bash
jj file track PATH...
jj restore
jj restore --from CHANGE PATH
jj abandon CHANGE
jj undo
```

Bookmarks and pushing:

```bash
jj bookmark list
jj bookmark set NAME -r CHANGE
jj bookmark delete NAME
jj tug
jj git push -c CHANGE
jj git push -b BOOKMARK
```

For new PRs, prefer `jj git push -c CHANGE`; use the generated bookmark name with GitHub tooling. Before pushing an existing bookmark, run `jj tug` when appropriate so it points at the intended commit.

## Git tool caveat

Git-oriented tools usually see a detached Git `HEAD` in jj repos. Before using them, make sure the intended work is committed in jj and `@` is sensible. Avoid `gh pr checkout`; prefer jj-native inspection/rebase commands.

## Conflicts

Conflicts live inside changes. Resolve by editing files, then re-check with `jj status`.
