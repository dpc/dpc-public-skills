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

- Inspect `jj status` and the complete mutable graph with `jj log -r 'mutable()'` before changing files. Do not limit this graph check or replace it with `heads(mutable())` or only the active ancestry.
- For exploratory history, use `jj log -n 30 [-r REVSET]`. Narrow the `revset` or `fileset` first, then request a larger explicit limit when needed. A bounded view never proves that older or other work is absent.
- Keep counts, scripted enumeration, and other completeness-sensitive queries uncapped unless their caller explicitly requests a limit.
- If `@` is not the most recent child, or the base is not clearly `master`/`main`, assume history editing or branch work may be in progress. Avoid guessing.
- If `@` already contains unrelated work, preserve it without taking ownership of it. Give an undescribed change a neutral `wip: previous changes` description, then create a clean child for the new task when building on it is safe. Do not finish, split, squash, rebase, or otherwise reorganize unknown work merely to prepare the workspace.
- Avoid creating an alternate line of history when a clean child is sufficient. If the existing work is broken, its intended parent is unclear, or building on it could interfere with either task, stop and ask which revision to use rather than guessing.
- Choose the parent for the new work. Reuse empty `@` or create one with `jj new PARENT`.
- Before editing files, describe `@` with the planned work, e.g. `jj desc -m "wip(scope): planned work"`.
- Make the changes in `@`.
- When ready, either squash into an existing recent mutable change or replace the initial `wip` message with a final description.
- Ensure description updates and verification succeed before creating a new empty child with `jj new`; `@` should be empty at rest.
- If a description update, verification, or history command fails, stop further history mutations. Record the affected stable change IDs and use them to inspect and resume the work instead of relying on shifted `@`/`@-` references.

Commit complete work without waiting for user approval. Use `wip(scope): ...` for the initial intent and for incomplete work.

Small prerequisite repairs are part of the requested task when they are necessary to proceed, low-risk, and tightly bounded. Keep such a repair separate when practical and report it with the main change. Stop and ask before proceeding if the repair is substantial, changes behavior beyond the task, has uncertain intent, or would require reorganizing someone else's work.

## Noninteractive history editing

Check the installed command-line help before using unfamiliar flags. Do not assume
`jj describe --file` or `jj diff --check` exists. Run the project's verification
commands; displaying a diff does not replace verification.

Use `jj describe --stdin` for multiline descriptions, including file input:

```bash
jj describe --stdin < description.txt
```

Agent shell commands cannot open an editor. Never use bare `jj squash` when
both the source and destination may have descriptions: Jujutsu opens an editor
to combine them.

Choose the description and history shape deliberately:

- Use `-m "COMPLETE DESCRIPTION"` to compose or preserve the complete final
  description.
- Use `-u` only when intentionally omitting the source description from the
  destination and retaining the destination description.
- Use `-k` only when intentionally retaining the emptied source revision.
  This retains its description and changes history shape, so it is not the
  usual way to finish a fixup.

For example:

```bash
# Compose the final description and abandon the emptied source revision.
jj squash --into @- -m "COMPLETE DESCRIPTION"

# Retain an empty source revision and its description intentionally.
jj squash --into @- -k
```

## Common commands

Inspect:

```bash
jj status
jj log -n 30
jj log -n 30 -r REVSET
jj log -n 30 PATH
jj diff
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
# Keep the destination description and retain the emptied source intentionally.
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
