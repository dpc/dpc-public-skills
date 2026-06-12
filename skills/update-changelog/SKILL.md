---
name: update-changelog
description: "Update `CHANGELOG` or `CHANGELOG.md` from recent jj history. Use when adding or revising Unreleased entries or release notes."
user-invocable: true
---

# Update Changelog

Update the repository changelog with changes between the last release and the current version (`@`) that are not yet incorporated. If `CHANGELOG.md` does not exist, use `CHANGELOG` instead.

## Activation

Use this skill when adding or revising changelog entries from recent history.

If `.jj/` exists, read and follow the `jujutsu` skill first before running jj history commands.

## Related Skills

- `jujutsu` - Read first in repositories with `.jj/`.
- `conventional-commit` - Use when the same task also involves refining commit descriptions.

## Step-by-Step Process

### 1. Determine baseline version
If no baseline version is provided, use the most recent tag. You can find it with `jj log -r 'latest(tags())' --no-graph -T 'tags ++ "\n"'`.

### 2. Find the commits from jj

Use the following commands to gather commit information:

```bash
# Get the baseline version (if not provided)
jj log -r 'latest(tags())' --no-graph -T 'tags ++ "\n"'

# Get all commits since the baseline version
jj log -r '<baseline-version>..@'
```

Use the tag name as the baseline revision in the revset above.

When deciding what is changelog-worthy, explicitly inspect the actual changes, not just commit subjects. Prefer `jj log -r '<baseline-version>..@' -p` for a patch view of the range, and use `jj show <revision>` for any commit that needs closer review.

### 3. Update the changelog
Read the existing changelog file (`CHANGELOG.md`, or `CHANGELOG` if missing) and check if there are changes not yet incorporated, then add them. Always add them to the "Unreleased" section only. If there is none yet, add it at the top in the same style as the existing changelog (for example, `## Unreleased` vs `## [Unreleased]`).

## Ground Rules When Writing Changelogs

### Content Guidelines
* Focus on **notable changes** that affect users (features, fixes, breaking changes)
* Mention pull requests (`#NUMBER`) when available, but not raw commit hashes
* Ignore insignificant changes (typo fixes, internal refactoring, minor documentation updates)
* Group related changes together when appropriate
* Order entries by importance: breaking changes first, then features, then fixes

### Style Guidelines
* Use valid markdown syntax
* Start each entry with a past-tense verb or descriptive phrase
* Keep entries concise but descriptive enough to understand the change
* Use bullet points (`*` or `-`) for individual changes
* Format code references with backticks (e.g., `` `foo.cleanup` ``)

### Example Format

```markdown
## 2.13.0

* Added multi-key support to the `|sort` filter.  #827
* Fixed `not undefined` with strict undefined behavior.  #838
* Added support for free threading Python.  #841

## 2.12.0

* Item or attribute lookup will no longer swallow all errors in Python.  #814
* Added `|zip` filter.  #818
* Fixed `break_on_hyphens` for the `|wordwrap` filter.  #823
* Prefer error message from `unknown_method_callback`.  #824
* Ignore `.jinja` and `.jinja2` as extensions in auto escape.  #832
```

### Good vs. Bad Examples

**Good:**
* `Fixed an issue with the TypeScript SDK which caused an incorrect config for CJS.`
* `Added support for claim timeout extension on checkpoint writes.`
* `Improved error reporting when task claim expires.`

**Bad:**
* `Fixed bug` (too vague)
* `Updated dependencies` (insignificant unless it fixes a security issue)
* `Refactored internal code structure` (internal change, not user-facing)
* `Fixed typo in comment` (insignificant)

## Notes

* If the current changelog already has an "Unreleased" section with content, append to it rather than replacing it
* Preserve the existing changelog style and formatting (headings, bullet style, ordering, and spacing)
* Treat the current working-copy revision `@` as the "current version"
* When in doubt about whether a change is significant, err on the side of including it
