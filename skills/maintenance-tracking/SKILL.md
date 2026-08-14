---
name: maintenance-tracking
description: Use when a project needs a lightweight, hand-edited MAINTENANCE.md to remember recurring maintenance tasks and their completion dates.
---

# Maintenance Tracking

Use a project-root `MAINTENANCE.md` as a human-readable reminder for recurring
work. Keep it short enough that maintainers can inspect and update it directly.

Give each recurring task its own section. Record:

- `Frequency`: a plain-language cadence, such as `Every 6 months` or
  `Before each release`.
- `Last completed`: an ISO 8601 date (`YYYY-MM-DD`), or `Never` when the task
  has not been completed.
- brief instructions that let the next maintainer repeat the task without
  reconstructing it from history.

After performing a task, update `Last completed` to the date the work actually
finished. Do not advance the date for attempted, partial, or planned work. Add,
remove, or revise task sections by editing the Markdown when project needs
change.

Example:

```markdown
# Maintenance


## Review supported toolchains

- **Frequency:** Every 6 months
- **Last completed:** Never

Check upstream support windows, update the documented minimum versions, and run
the project's normal test suite. After the review is complete, replace `Never`
with the date the review was completed in `YYYY-MM-DD` form.
```

Do not add a TOML ledger, generator, schema, hash, validation tool, CI check, or
scheduled automation unless the project specifically requests it. The Markdown
file is the record; do not create a second source of truth. If tracking a task
would cost as much as doing it, simplify or omit the tracking mechanism rather
than creating more maintenance work.
