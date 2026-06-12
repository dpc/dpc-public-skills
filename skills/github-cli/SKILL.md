---
name: github-cli
description: Use GitHub CLI (`gh`) for common GitHub tasks like checking pull requests, reading issues, searching, and opening repository pages.
user-invocable: true
advertise: true
---

# GitHub CLI (`gh`) common workflows

For a shorter command list, see `CHEATSHEET.md` in the same skill directory.

## Posting as a user

When posting on behalf of the user in Issues, PRs and Discussions prefix each message
with:

```
*Comment by <harness>/<model>*
```

Where `harness` is the current coding harness (e.g. Tau, Claude, Codex), and
`model` current agent model (e.g. `gpt-5.5`).

## Writing PR descriptions as a user

When creating PRs on behalf of the user prefix the description with:

```
*PR published by <harness>/<model>*
```

Start with a one paragraph `Summary` section, then informative and descriptive `Details`.

If you mention "Testing", do not explain how you tested it, but only how other
people and reviewers could test your work. Skip if not feasible or does not apply.

## Safety in jj repos

If `.jj/` exists, read and follow the `jujutsu` skill first before using any `gh` command that mutates local Git state.

Safe read-only commands include:

- `gh auth status`
- `gh pr list`
- `gh pr status`
- `gh pr view`
- `gh pr diff`
- `gh pr checks`
- `gh issue list`
- `gh issue status`
- `gh issue view`
- `gh search prs`
- `gh search issues`
- `gh repo view`
- `gh browse`
- `gh api`

Avoid these in jj repos unless the user explicitly asks for them and the workflow is handled carefully:

- `gh pr checkout`
- `gh pr create`
- `gh pr merge`
- `gh repo clone`
- any other `gh` command that changes local Git state or remote GitHub state

Note that some commands affect GitHub state without touching local Git, for example:

- `gh pr comment`
- `gh pr review`
- `gh issue create`
- `gh issue comment`
- `gh issue edit`

These are usually safe for jj working copies, but they still mutate remote GitHub state and should only be used when the user asked for that action.

## Basics

- `gh` infers the current repository from the working directory.
- To avoid ambiguity, prefer `-R OWNER/REPO` on repo-specific commands.
- Check authentication with `gh auth status`.
- For scriptable output, prefer `--json ... --jq '...'`.
- In agent/non-interactive use, prefer explicit flags like `--title`, `--body`, and `--body-file` instead of prompts or editors.

## Common goals

### See what needs my attention

Show PRs related to you in the current repo:

```bash
gh pr status
```

Show issues related to you in the current repo:

```bash
gh issue status
```

Find open PRs requesting your review across GitHub:

```bash
gh search prs --review-requested=@me --state=open
```

Find open issues assigned to you across GitHub:

```bash
gh search issues --assignee=@me --state=open
```

## List pull requests in a repo

List open PRs:

```bash
gh pr list -R OWNER/REPO
```

List your PRs:

```bash
gh pr list -R OWNER/REPO --author @me
```

List PRs with labels:

```bash
gh pr list -R OWNER/REPO --label bug --label "priority 1"
```

Search PRs in one repo with GitHub query syntax:

```bash
gh pr list -R OWNER/REPO --search "status:success review:required"
```

List merged PRs matching a commit SHA:

```bash
gh pr list -R OWNER/REPO --search "<SHA>" --state merged
```

## Read one pull request

Show the PR summary:

```bash
gh pr view 123 -R OWNER/REPO
```

Show the PR including comments:

```bash
gh pr view 123 -R OWNER/REPO --comments
```

Show the diff:

```bash
gh pr diff 123 -R OWNER/REPO
```

List only changed file names:

```bash
gh pr diff 123 -R OWNER/REPO --name-only
```

Show CI checks:

```bash
gh pr checks 123 -R OWNER/REPO
```

Watch checks until they finish:

```bash
gh pr checks 123 -R OWNER/REPO --watch
```

Open the PR in the browser:

```bash
gh pr view 123 -R OWNER/REPO --web
```

Get structured PR data:

```bash
gh pr view 123 -R OWNER/REPO \
  --json number,title,author,state,reviewDecision,mergeStateStatus,url
```

## Find pull requests by reviewer, author, or status

Across GitHub, find PRs authored by you:

```bash
gh search prs --author=@me --state=open
```

Find PRs requesting your review in a specific repo:

```bash
gh search prs --repo OWNER/REPO --review-requested=@me --state=open
```

Find failing PRs in a repo:

```bash
gh search prs --repo OWNER/REPO --checks=failure --state=open
```

Find draft PRs in a repo:

```bash
gh search prs --repo OWNER/REPO --draft
```

Notes:

- `gh pr list` is best for one repository.
- `gh search prs` is better for cross-repo and global searches.

## List and read issues

List open issues:

```bash
gh issue list -R OWNER/REPO
```

List all issues, including closed:

```bash
gh issue list -R OWNER/REPO --state all
```

Filter issues by label, assignee, or milestone:

```bash
gh issue list -R OWNER/REPO --label bug --assignee @me
```

Search issues in one repo:

```bash
gh issue list -R OWNER/REPO --search "error no:assignee sort:created-asc"
```

Show one issue:

```bash
gh issue view 456 -R OWNER/REPO
```

Show one issue with comments:

```bash
gh issue view 456 -R OWNER/REPO --comments
```

Open the issue in the browser:

```bash
gh issue view 456 -R OWNER/REPO --web
```

Get structured issue data:

```bash
gh issue view 456 -R OWNER/REPO \
  --json number,title,author,state,labels,assignees,url
```

## Search issues and PRs across GitHub

Search issues by text:

```bash
gh search issues "broken feature"
```

Search issues in one org or repo:

```bash
gh search issues "panic" --owner rust-lang

gh search issues "panic" --repo rust-lang/rust
```

Search both issues and PRs together:

```bash
gh search issues "wallet recovery" --include-prs
```

Exclude qualifiers with `--` before the query:

```bash
gh search issues -- "crash -label:duplicate"
```

## Inspect a repository

Show repo summary and README:

```bash
gh repo view OWNER/REPO
```

Open the repo home page in a browser:

```bash
gh repo view OWNER/REPO --web
```

Get structured repo metadata:

```bash
gh repo view OWNER/REPO \
  --json nameWithOwner,description,defaultBranchRef,viewerPermission,url
```

## Jump from terminal to browser

Open issue or PR `123` in the current repo:

```bash
gh browse 123
```

Open a file at a line:

```bash
gh browse path/to/file.rs:120 -R OWNER/REPO
```

Print the URL without opening a browser:

```bash
gh browse 123 -R OWNER/REPO --no-browser
```

Open repository actions, releases, or settings:

```bash
gh browse -R OWNER/REPO --actions
gh browse -R OWNER/REPO --releases
gh browse -R OWNER/REPO --settings
```

## Prefer JSON output when the result will be processed

List PR numbers and titles in a compact machine-readable form:

```bash
gh pr list -R OWNER/REPO \
  --json number,title,author \
  --jq '.[] | "#\(.number) \(.title) (@\(.author.login))"'
```

List issue URLs:

```bash
gh issue list -R OWNER/REPO \
  --json number,title,url \
  --jq '.[] | [.number, .title, .url] | @tsv'
```

Useful notes:

- `--json` without field names prints the available JSON fields for that command.
- `--jq` is built into `gh`; a separate `jq` binary is not required.
- `--template` is available when Go-template output is more convenient than jq.

## Write actions

Use these only when the user explicitly asks for a GitHub mutation.

General guidance:

- Prefer explicit `-R OWNER/REPO`.
- Prefer non-interactive flags over prompts.
- In agent use, avoid `--editor`.
- Prefer `--body-file -` with stdin or `--body` for longer generated text.
- In jj repos, avoid commands that change local Git state like `gh pr checkout`.

### Create a pull request

Create a PR non-interactively:

```bash
gh pr create -R OWNER/REPO \
  --base main \
  --head USER:branch-name \
  --title "Short PR title" \
  --body "Summary, testing, and any issue links"
```

Create a draft PR:

```bash
gh pr create -R OWNER/REPO \
  --base main \
  --head USER:branch-name \
  --draft \
  --title "Short PR title" \
  --body "Draft description"
```

Important notes:

- `gh pr create` may push or fork if the branch is not already available remotely.
- `--head USER:branch-name` is the safest way to avoid interactive push/fork selection.
- `--dry-run` is not fully side-effect free; according to `gh` help, it may still push git changes.
- If you want browser-driven creation instead, use `gh pr create --web`.

### Jujutsu note for PR creation

In this environment, assume repos are jj+git colocated.

That means the main `gh` caveat is detached `HEAD`: `gh pr create` often needs an explicit `--head <bookmark-name>` instead of relying on the current Git branch.

Also, with `gh pr create --head ...`, `gh` expects that branch/bookmark to already exist on the remote. It does not reliably push it for you in jj-style workflows.

Recommended jj flow:

1. Create or update the commit(s) in jj.
2. Push the revision you want to send with `jj git push -c <change-id>`.
3. Use the auto-created bookmark name for `gh pr create --head <bookmark-name> ...`.

For new PRs, prefer `jj git push -c <change-id>` over inventing a bookmark name manually.

Example:

```bash
jj git push -c @-
gh pr create -R OWNER/REPO \
  --head <bookmark-name-from-push-output> \
  --base main \
  --title "Short PR title" \
  --body "Summary and testing"
```

For stacked-PR-heavy workflows, consider a jj-native helper such as `jj-spr` instead of plain `gh pr create`.

To rebase and update an existing jj-backed PR, inspect `headRefName`, rebase the PR change with `jj rebase -s <change> -o <base>` (not `-A`, which inserts and may rewrite unrelated descendants), then push the existing PR bookmark with `jj git push --remote origin -b <headRefName>`.

### Comment on a pull request

Add a PR comment:

```bash
gh pr comment 123 -R OWNER/REPO --body "Thanks, I tested this locally."
```

Edit your last PR comment:

```bash
gh pr comment 123 -R OWNER/REPO --edit-last --body "Updated comment text"
```

Delete your last PR comment:

```bash
gh pr comment 123 -R OWNER/REPO --delete-last --yes
```

### Review a pull request

Approve a PR:

```bash
gh pr review 123 -R OWNER/REPO --approve --body "Looks good to me."
```

Leave a non-approval review comment:

```bash
gh pr review 123 -R OWNER/REPO --comment --body "I checked the main flow and it looks reasonable."
```

Request changes:

```bash
gh pr review 123 -R OWNER/REPO --request-changes --body "Please add coverage for the failure case."
```

### Merge a pull request

Squash-merge a PR:

```bash
gh pr merge 123 -R OWNER/REPO --squash
```

Enable auto-merge:

```bash
gh pr merge 123 -R OWNER/REPO --auto
```

Safer merge with head verification:

```bash
gh pr merge 123 -R OWNER/REPO --squash --match-head-commit <SHA>
```

Important notes:

- Merge queues may change behavior: `gh` can enable auto-merge or add the PR to a queue.
- `--match-head-commit <SHA>` is useful to avoid merging if the PR changed since inspection.
- `--delete-branch` mutates local and remote branch state; be extra careful in jj or colocated repos.

### Create an issue

Create an issue non-interactively:

```bash
gh issue create -R OWNER/REPO \
  --title "Issue title" \
  --body "Steps to reproduce, expected behavior, actual behavior" \
  --label bug
```

Assign yourself while creating it:

```bash
gh issue create -R OWNER/REPO \
  --title "Issue title" \
  --body "Details" \
  --assignee @me
```

### Comment on an issue

Add a comment:

```bash
gh issue comment 456 -R OWNER/REPO --body "I can reproduce this on main."
```

Edit your last issue comment:

```bash
gh issue comment 456 -R OWNER/REPO --edit-last --body "Updated reproduction details"
```

### Edit an issue

Update title/body:

```bash
gh issue edit 456 -R OWNER/REPO \
  --title "Updated title" \
  --body "Updated body"
```

Add/remove labels and assignees:

```bash
gh issue edit 456 -R OWNER/REPO \
  --add-label bug \
  --remove-label triage \
  --add-assignee @me
```

### Browser-first write flow

If terminal-safe mutation is unclear, prefer browser handoff:

```bash
gh pr comment 123 -R OWNER/REPO --web
gh issue comment 456 -R OWNER/REPO --web
gh pr create -R OWNER/REPO --web
gh issue create -R OWNER/REPO --web
```

## API escape hatch

Use `gh api` when higher-level `gh` commands do not expose the data you need.

List releases for the current repo:

```bash
gh api repos/{owner}/{repo}/releases
```

Fetch one issue as raw API JSON:

```bash
gh api repos/OWNER/REPO/issues/456
```

Fetch PR review comments:

```bash
gh api repos/OWNER/REPO/pulls/123/comments
```

Extract fields directly from API output:

```bash
gh api repos/OWNER/REPO/issues --jq '.[].title'
```

Notes:

- `gh api` does not use `-R`; instead it supports `{owner}` and `{repo}` placeholders from the current repo.
- To target another repo with placeholders, set `GH_REPO=OWNER/REPO` for that command.
- Use `--paginate` when an endpoint is paginated.

## Recommended defaults for agent use

When using `gh` as an agent:

1. Prefer read-only commands first.
2. Prefer explicit `-R OWNER/REPO` unless the current directory clearly identifies the correct repo.
3. Prefer `--json` and `--jq` for structured data extraction.
4. Use `gh browse --no-browser` when you need a GitHub URL without opening a browser.
5. Use `gh api` only when `gh pr`, `gh issue`, `gh search`, or `gh repo` cannot provide the needed data.
6. For mutations, avoid prompts and editors; use explicit flags like `--title`, `--body`, and `--body-file`.
7. In jj repos, do not use `gh pr checkout`, and be careful with any command that may push, merge, or delete branches.
8. In jj repos, prefer this PR flow for new PRs: `jj git push -c <change-id>` -> `gh pr create --head <bookmark-name-from-push-output>`.
9. Since our jj repos are colocated, detached `HEAD` is the main `gh` caveat; prefer `gh pr create --head <bookmark-name>` after `jj git push`.
