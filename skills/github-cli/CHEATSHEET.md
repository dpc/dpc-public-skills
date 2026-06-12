# GitHub CLI cheatsheet

Short list of `gh` commands most useful in agent work.

## Setup / targeting

Check auth:

```bash
gh auth status
```

Target a specific repo explicitly:

```bash
gh pr list -R OWNER/REPO
```

In our colocated jj repos, the main caveat is detached `HEAD`, not repo detection.

## Pull requests

See PRs relevant to you in the current repo:

```bash
gh pr status
```

List open PRs:

```bash
gh pr list -R OWNER/REPO
```

Read one PR:

```bash
gh pr view 123 -R OWNER/REPO
```

Read PR with comments:

```bash
gh pr view 123 -R OWNER/REPO --comments
```

Show changed files:

```bash
gh pr diff 123 -R OWNER/REPO --name-only
```

Show CI checks:

```bash
gh pr checks 123 -R OWNER/REPO
```

## Issues

See issues relevant to you in the current repo:

```bash
gh issue status
```

List open issues:

```bash
gh issue list -R OWNER/REPO
```

Read one issue:

```bash
gh issue view 456 -R OWNER/REPO
```

Read issue with comments:

```bash
gh issue view 456 -R OWNER/REPO --comments
```

## Search

PRs requesting your review:

```bash
gh search prs --review-requested=@me --state=open
```

Issues assigned to you:

```bash
gh search issues --assignee=@me --state=open
```

Repo-scoped issue search:

```bash
gh issue list -R OWNER/REPO --search "panic no:assignee"
```

Cross-GitHub issue search:

```bash
gh search issues "panic" --repo OWNER/REPO
```

## Browser handoff

Open PR or issue in browser:

```bash
gh browse 123 -R OWNER/REPO
```

Print URL only:

```bash
gh browse 123 -R OWNER/REPO --no-browser
```

Open a file at a line:

```bash
gh browse path/to/file.rs:120 -R OWNER/REPO
```

## JSON output

Compact PR list:

```bash
gh pr list -R OWNER/REPO \
  --json number,title,author \
  --jq '.[] | "#\(.number) \(.title) (@\(.author.login))"'
```

Compact issue list:

```bash
gh issue list -R OWNER/REPO \
  --json number,title,url \
  --jq '.[] | [.number, .title, .url] | @tsv'
```

## Safe write actions

Comment on PR:

```bash
gh pr comment 123 -R OWNER/REPO --body "Looks good."
```

Review PR:

```bash
gh pr review 123 -R OWNER/REPO --approve --body "Looks good to me."
```

Create issue:

```bash
gh issue create -R OWNER/REPO --title "Issue title" --body "Details"
```

## JJ-specific PR creation

In jj repos, prefer:

```bash
jj bookmark create my-change -r @-
jj bookmark track my-change
jj git push --bookmark my-change
gh pr create -R OWNER/REPO --head my-change --base main \
  --title "PR title" --body "Summary"
```

Because colocated jj repos usually have detached `HEAD`, prefer explicit `--head my-change` as shown above.

## Escape hatch

Use raw API when higher-level commands are insufficient:

```bash
gh api repos/OWNER/REPO/issues/456
```
