---
name: dpc-rust-distilled-diff
description: Produce understanding-optimized distilled diffs of Rust codebase changes. Use when asked to distill Rust code changes for context transfer, review handoff, or quick understanding.
user-invocable: true
---

# Rust Distilled Diff

## Goal

The result of this work must be a path to a file containing a single diff-like document and nothing else.

The output file must contain a simplified, minimized version of a diff, prepared according to the instructions below.

This distilled diff is created to save the reader's time by keeping only the most important bits. The reader will have access to the original diff and the commit description if they are interested in any details.

## General approach

You MUST follow the edit-in-file approach described below.

### Prepare file

Use `working_document="$(mktemp --tmpdir distilled-diff-XXXXXX)"` to create an empty working document, then overwrite its content with `<cmd> > "$working_document"`, where `<cmd>` is usually `git show <commit-id>` or `jj show --git <change-id>`.

### Calculate target

Record the byte count of the original diff, e.g. `baseline=$(wc -c < "$working_document")`. This is the `baseline`.

Use `awk -v baseline="$baseline" 'BEGIN { print int(baseline ^ 0.85 + 100) }'` to calculate the `target` size of the distilled diff.

### Editing loop

Edit the file, removing as much as you can, according to the rules below.

Remove commit description and similar non-diff content if still there.

Go over the file in 50-line chunks, and for each ask yourself:

* Which rules of thumb are applicable here?
* Is this part really necessary for the busy reader to get the most important parts of the change?
* Is context (struct, impl block, method/function) clear?

You must ensure that the reader sees only the most important parts of what changed. The reader can always look at the full diff to clarify details, so it is safe to skip things.

### Target check

Use `wc -c < "$working_document"`. If your current version is not smaller than the `target`, you FAILED. Do another pass of the editing loop and be more aggressive.

## Editing rules

You are distilling a _diff_. You can use the commit description to guide your judgment, but focus on producing a distilled version of the diff itself. Do not attempt to edit, restate, or repeat the commit description.

Remain faithful to the original diff. The reader needs to be able to clearly match the distilled version to the original. Prefer skipping whole irrelevant parts and hunks. Skip whole context lines that don't seem relevant (use `// ...`). Omit or abbreviate verbose inline parts. Do NOT rephrase or introduce pseudo-code. If necessary, use `/* ... */` or `// ...` for skipped code.

A normal diff does not contain all semantic context lines. For example, a change in a long `impl` block or a long function might not show the type name, function name, or signature around it. Add these lines, even artificially, so the reader always knows where the important changes are being made.

DO NOT describe chunks that were skipped. If something is non-essential, it does not need to be mentioned in any way.

### Rules of thumb

These are typically true. Deviate only if you have a strong justification.

#### Important — retain

* structural changes to essential domain, data, serialization, or schema types

#### Useless — remove entirely

* lock files and other mechanical files
* import statements
* function bodies, unless they are central to the change being made
* glue code and script updates
* test code
* documentation updates
* utility methods
* lengthy documentation or docstrings for external consumption

#### Abbreviate or inline-skip

Replace with `// ...`, `(...)`, `/* skipped */`, etc.:

* unrelated context lines
* unrelated function arguments
* unrelated function call arguments
* unrelated struct fields
* unrelated struct initialization fields
* trait bounds
* `derive` attributes for basic traits (`Debug`, `Clone`)

#### Simplify diff format

The output does not need to be valid Git diff format.

For example, standard diff output is overly verbose:

```
diff --git a/crates/foo/src/bar.rs b/crates/foo/src/bar.rs
--- a/crates/foo/src/bar.rs
+++ b/crates/foo/src/bar.rs
@@ -13,7 +13,7 @@
...
```

Simplify it to a single line:

```
diff crates/foo/src/bar.rs
@@ -13,7 +13,7 @@
...
```
