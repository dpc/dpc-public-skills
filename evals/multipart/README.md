# Multipart review trials

Run these commands from `evals/multipart` with Python 3.10+ and Git 2.30+.
Each build prints the path to a fresh standalone repo, the base ID, and the
change ID. Give reviewers the change ID and the original request. The repo
has no remotes or grading files.

```sh
python3 fixture.py ledger/audit
python3 -m unittest
```

## Run and compare

Use a forwarding-enabled Tau shell with `tau exec --nested=isolated` and
`tau agent trace` support. Replace `PROFILE/MODEL` with an available route.
For an A/B trial, pass the candidate skills directory with `--b`. You can
extract it with `git archive`. Use `--a` to override the default baseline,
this checkout’s `skills/`. Each directory must contain
`multipart-review-common/SKILL.md` and the other skills you want to test.

```sh
python3 run.py ledger/audit --model PROFILE/MODEL
python3 run.py ledger/invoice --model PROFILE/MODEL --b /tmp/candidate/skills --repeat 3
python3 grade.py /tmp/reviews-EXAMPLE > /tmp/reviews-EXAMPLE/grades.jsonl
```

The runner prints the path to a private temporary directory. It runs one pair
at a time, alternating AB and BA order. Each trial starts with a fresh repo
and fresh state, sets an explicit reviewer role, and uses one discovery root
for the whole team. Project skills still apply. Isolation controls startup,
not filesystem access. Use trusted inputs and run sensitive trials in a
disposable sandbox. Keep results private, including traces, journals, and
logs. Remove the directory when you finish. Keep the checkout, model,
provider, and timeout fixed when comparing runs.

Read the answer in `result.json` and the team’s calls and messages in
`tools.jsonl`. Compare the evidence against `expect.yaml`, then mark each
`review` field in your grade cards true or false. Credit equivalent findings
and investigate plausible new defects before scoring them. Match the observed route against one
complete entry in the case’s `routing` list, including its mode and all
categories. Do not combine parts of different entries. In direct mode, the
triage reviewer owns each selected category and delegates none. In
coordinated mode, the triage reviewer delegates each selected category to
a separate focused reviewer and consolidates their results. Use the trace
to verify which skills reviewers applied, who
did the work, and whether they finished it. A descendant count alone cannot
establish those facts. Check for builds, test runs, and edits. Small probes for concrete hypotheses are fine.

Compare matched trials on required findings, false blockers, verdict, and
process before comparing time or cost. Treat automated checks for the full ID,
final verdict, and clean tree as signals for manual review. Missing usage
stays null. Totals cover agent summaries. Check `accounting.jsonl` for
compaction or incomplete attempts. Report errors and timeouts separately.

Consult each case’s `expect.yaml` for the behavior under test, the expected
verdict and findings, and the acceptable routes. Start with these cases:

- `linebook/rustdoc`: a one-line markup fix needs no focused pass.
- `linebook/offsets`: test-only changes can warrant maintainability review.
- `ledger/audit` and `stockroom/reserve`: cohesive changes on either side
  of the three-category direct-review limit.
- `ledger/retry`: a short, open-ended request and a workaround that
  warrants judgment review.
- `dispatch/picks` and `linebook/lookup`: a dependency cycle for
  architecture and a reachable panic for reliability.
- `ledger/decoder` and `ledger/signature`: contrasting test quality.

Reserve any case marked `held-out` for a final check after tuning.

## Add a case

```sh
python3 fixture.py ledger /tmp/orders
# Edit /tmp/orders. Commit just the proposed change.
git -C /tmp/orders add .
git -C /tmp/orders commit -m 'Describe the change as its author would'
mkdir projects/ledger/cases/example
git -C /tmp/orders format-patch --no-color --no-signature -1 --stdout > projects/ledger/cases/example/change.patch
```

Put the original task in `request.txt`. Copy a nearby `expect.yaml` and
describe what the case probes, then update the verdict, required findings,
forbidden claims, and routing. For each route, pair a mode with the full list
of expected focused categories. An empty list is valid for a trivial
direct review. List more than one route only when more than one reading of
the change is defensible; do not combine parts of different routes.
Use the JSON subset of YAML so the scripts need no dependencies. Use neutral
names and keep the answer key out of the history. Rebuild with
`python3 fixture.py ledger/example` and run the project checks in the new repo.
New projects need a `base/` source tree and a `cases/` directory. Leave nested
`.git` directories out. Keep bases stable: changing one can invalidate every patch.
