---
name: jujutsu
description: "Jujutsu (`jj`) version control system. MUST read before making any changes."
user-invocable: true
advertise: true
---

# Jujutsu

## Related Skills

- `conventional-commit` - Use for Conventional Commit wording and commit description updates.

Jujutsu is a Git-compatible version control system with a mutable working-copy commit.

## Core Concepts

### Change IDs vs commit IDs

- **Change ID**: Stable across rewrites
- **Commit ID**: Git commit id that changes on every change

Prefer change IDs when referencing revisions in commands.

### The working copy is a commit

The working directory is always the current change, `@`. There is no staging area.
Any `jj` command snapshots the working copy.

Useful inspection commands:

```bash
jj status
jj diff
jj log
jj log [paths...] # research file history
jj show --git <change>
```

### Node symbols in `jj log`

- `@` - current working-copy change
- `○` - mutable change
- `◆` - immutable change
- `×` - conflicted change

## Preferred Workflow: "The push-out workflow"

Make new changes to `@` then squash or push them out, to keep `@` empty
and ready for further changes.

- Inspect `jj log` and `jj status` before starting making changes.
- If `@` not the most recent child could be in the middle of history editing. If `master` or `main` is not the base ancestor you might be working on a branch of some kind. Possibly confirm with the user.
- If `@` already contains unrelated work, finish or separate/squash it first. Consider if these changes belong to recent mutable changes (`jj log -r 'mutable() & ::@'`) that were being worked on squash them with `jj squash -t <change> <paths...>` if so.
- Decide on top of which existing change (typically `master`/`main` branch) the new changes should be done. Reuse the current `@` or `jj new <parent>` a new one.
- Make changes(s) in `@`.
- For each logical change decide: either squash into existing recent mutable change, or create a new change with proper description.
- At the end `@` should be empty.

If your changes are completely and likely ready to commit, commit right away with proper description without user asking for it. You can always adjust them later with `jj squash -t ...` and/or `jj absorb`.

Prefer to keep even incomplete changes in a separate parent change. Use `wip(scope)` prefix and short description for such changes.

## Common Commands

### Create and move between changes

```bash
# Create a new empty child change and make it the new @
jj new -m "wip: pending"

# Create a new child change from a specific parent
jj new -m "wip: pending" <parent>

# Edit an existing change
jj edit <change>

# Rebase one change
jj rebase -r <change> -A <new-parent>

# Rebase a change and its descendants
jj rebase -s <root-change> -A <new-parent>
```

### Refine commit contents

Prefer non-interactive commands in agent contexts. Pass messages with `-m` instead of relying on an editor prompt.

```bash
# Give the current change a description
jj desc -m "type(scope): summary"

# Move current changes into an earlier change
jj squash -u -k --into <change>

# Extract selected paths into a new parent change behind @
jj split -A @- -B @ -m "type(scope): summary" [paths...]

# Automatically distribute changes to the commits that last touched those lines
jj absorb
```

### Track files

New files may appear as untracked. Track them before relying on `jj diff`, `jj squash`, or similar commands.

```bash
# Track specific files
jj file track path/to/file1 path/to/file2

# Track all untracked files in a directory
jj file track path/to/dir/
```

### Restore or abandon

```bash
# Restore the whole working copy from the parent of @
jj restore

# Restore one path from another change
jj restore --from <change> path/to/file.txt

# Abandon a change entirely
jj abandon <change>

# Undo the last jj operation
jj undo
```

## Bookmarks and Pushing

Bookmarks are jj's branch-like pointers.

```bash
# Set a bookmark to a specific change
jj bookmark set my-feature -r <change>

# List bookmarks
jj bookmark list

# Delete a bookmark
jj bookmark delete my-feature

# Personal alias: move bookmarks like master forward to the latest non-empty ancestor of @
jj tug
```

When the user asks you to push changes:

```bash
# Push a bookmark
jj git push -b <bookmark-name>

# Prefer this for pushing a change directly, especially for new PRs
jj git push -c <change>
```

For new PRs, prefer `jj git push -c <change>`. It generates a bookmark name automatically.
If pushing an existing bookmark, run `jj tug` first when appropriate so the bookmark points at the intended commit.

## Git Interoperability

Commands that expect a Git repository will usually see jj state as a detached Git HEAD.
Before switching to Git-oriented tools, ensure the intended work is committed in jj and `@` is in a sensible state.

## Conflicts

Conflicts live inside changes. Resolve them by editing the files or by applying follow-up fixes and then re-checking `jj status`.

## Best Practices Summary

- Keep `@` light.
- Use one logical change per commit.
- Prefer change IDs over commit IDs.
- Track new files explicitly when needed.
- Use `jj push-out` when mixed changes in `@` should become a separate earlier commit.
- Use `jj tug` before pushing existing bookmarks.
