---
name: cargo-crev-review
description: Use when asked to review a crates.io crate version, draft an unsigned cargo-crev package review proof, or pick Rust dependencies that need those reviews.
advertise: false
editor-notes: |
  The Tau-specific advertise flag keeps this skill searchable but out of the default prompt.
  Fresh-context reviewers intentionally handle one crate version each.
---

# Draft cargo-crev package reviews

Review one crates.io crate version per agent. Draft the proof. Leave editing, signing, storing, and any publication to the user. Trust proofs and unrelated audits are out of scope.

## Set up and select

1. Run `cargo crev id current`. If it fails, stop. If no identity is configured, ask the user to run `cargo crev id new --github-username <them>`. Check that their proof repository is set up and reachable (`cargo crev repo dir` gives the local path). Stop and ask the user if it is not.
2. Run `cargo crev update` once at session start, before candidate discovery or querying prior reviews. Record which repositories failed to refresh. If some refreshed, proceed; if none did, stop and tell the user. Refresh again only if the results may be stale or the user asks.
3. If the user specified a crate/version, use it. Otherwise agree on selection criteria, then capture:

   ```sh
   cargo crev verify --show-reviews true --show-downloads true \
     --show-loc true --show-flags true --force-print-header \
     > target/crev-verify.txt 2>&1
   ```

   Reuse this capture throughout the session, including among reviewers. Recapture only on request or if the dependency tree changes. Request only these columns, not `--show-all`; query extra columns separately for individual crates. Use the header to locate fields. Exit 255 means some dependencies did not verify; check for empty output or actual errors before treating it as failure.

   If status is `N/A`, stop and ask the user to configure trust (`cargo crev trust <id>`). By default keep only `none`: skip `local` and `pass`, and consider `flagged` or `dangerous` only if asked. Rank by fewest total reviews across all versions, then lowest total downloads (both are the second sub-column), then prefer `CB` (custom build). Include the user's own crates. User criteria override these defaults. Propose only the top candidate and confirm it; after publication, choose the next from the saved capture unless recapture is warranted.

## Coordinate multiple reviews

Assign each version to a separate fresh-context review agent. If you cannot assign fresh-context agents, ask the user to narrow the request to one version at a time. Supply this entire skill, exact crate/version, YAML template with identity, URL and package digest filled in, capture path if available, target thoroughness from the size guidance, and user constraints. Have reviewers read the capture without rerunning verification. Reduce parallelism rather than omit context or evidence. Spot-check every report before handoff; return shallow or incomplete work for correction or redo it within the one-version-per-agent scope.

## Start the report

Before inspecting the selected crate, create `target/crev/reviews/<crate>-<version>.md`. Append positive and negative observations as you go; correct earlier notes with follow-ups, not rewrites. Use:

- **Review: <crate> <version>** — local source path, upstream URL (or unknown), verified commit and version tag (or n/a), outcome (`pass`, `partial`, `fail`).
- **External verification** — evidence, matches and differences.
- **Code review findings** — scope and evidence described below, grouped by file or theme.
- **Cross-check against existing reviews** — counts, agreement, disagreement and verdict.
- **Open questions / things skipped** — unresolved questions and omissions with reasons.
- **Draft review fields** — rating, thoroughness and understanding.

## Verify the published source before reading code

1. Set `SRC` to the output of `cargo crev crate dir <name> <version>`. Read `.cargo_vcs_info.json` for `git.sha1` and `path_in_vcs`; treat these as hints. If missing, record that and use tags.
2. Find upstream via `package.repository` in `Cargo.toml.orig`, then `package.homepage`, crates.io metadata, and web search if needed. Record all URLs tried and which resolved.
3. Cache the repository at `target/crev/review-cache/<crate>`; use `git clone --filter=blob:none` or, in an existing cache, `git fetch --tags origin`. Find the version tag: try `v<version>`, `<version>`, `<crate>-v<version>`, and `<crate>-<version>`. Check out the recorded commit hash if it exists upstream; otherwise use the tag’s commit. Verify that the tag points to the selected commit. Record the selection method, commit and tag, and report any disagreement.
4. Compare `SRC` to the checked-out `path_in_vcs` (repository root if empty or `.`). Start with `diff -r --brief`, then inspect full diffs. Exclude rewritten `Cargo.toml`, `Cargo.toml.orig`, `.cargo_vcs_info.json`, `.cargo-ok`, `Cargo.lock`, `.gitignore`, `.gitattributes`, and `target/` from the tree diff. Separately diff published `Cargo.toml.orig` against upstream `Cargo.toml`; allow only clear workspace normalization (inherited fields inlined, workspace stanza removed, path dependencies resolved to versions). For each unexpected difference, record the path and describe the change.
5. A pass means the package matches upstream at the commit bearing the advertised version tag, apart from expected differences. Record incomplete or failed verification and raise every discrepancy to the user. Stop before internal review on any partial or failed verification unless the user authorizes proceeding.

## Review the code

Before reading the code for review, record your planned thoroughness and justify it in one sentence. Estimate Rust LoC from the capture or `tokei <path> --type Rust`. The user can override the size defaults, not the evidence required to claim a level.

| Rust LoC | Default |
| --- | --- |
| Under 300 | `medium`; `high` only if requested |
| 300–1,500 | `medium` |
| Over 1,500 through 10,000 | `low` |
| Over 10,000 | `low` or `none`, subject to the limits below |

If the crate is too large to read fully (roughly over 1,500 Rust LoC), randomly select at least 10 Rust files (all if fewer); e.g. `find "$SRC" -name '*.rs' | shuf -n 10`. Record the randomized selection. Read every sampled file in full, trace its data flow, and check for red flags. A scan does not count as a full read. Apply the mandatory checks to the whole crate.

Verify what executable code does, not what names, comments, docs, or tests promise. Note misleading claims, unexplained code or data, and unresolved questions rather than guessing intent. Form your own judgment before reading prior reviews.

### Every level

- Before code, read both manifests, top-level docs/README and crate-level rustdoc. Record a 1–3 sentence claims baseline from these and manifest metadata (description, keywords, categories, homepage, docs, repository, features). Record any capability beyond those claims, including I/O, processes, environment access, FFI, unsafe code, or unrelated dependencies.
- Read every custom build script and proc-macro entry point in full. In build scripts flag network or shell calls, writes outside `OUT_DIR`, access to credential files, environment exfiltration, obfuscated strings, and embedded binaries.
- Check every manifest dependency against the stated purpose; flag Git/path dependencies in the published manifest.
- Enumerate every unsafe block (e.g. `rg -n 'unsafe' "$SRC"`); read surrounding code and assess soundness concretely.
- Inspect FFI (`extern "C"`, `bindgen`, linked libraries); name each C dependency and its purpose.
- Record LoC, file count and results for all these checks, including absent surfaces. Map coverage per file: **read in full**, **read in full (red-flag scan only)**, **read partially (lines X–Y)**, or **not read**, with reasons for omissions. For each red flag, record its file:line and explain whether it matters.

### Additive depth

- **`none`**: Mandatory checks only. Use for trivial crates or issue/advisory-only proofs, not endorsement. No `positive` or `strong`.
- **`low`**: Enumerate and open each Rust file; scan all for red flags and inspect hits. Look for unsafe/raw pointers, `transmute` and `from_raw`; process or shell invocation; environment reads; unexpected network clients/sockets; suspicious `include_bytes!` or `include_str!` paths; encoded, embedded or obfuscated data; panics on untrusted input; surprising target-specific behavior; side-effectful `Drop`; and unbounded deserialization allocations. Record concerns even if inconclusive.
- **`medium`**: Read all non-test files and every file in `src/` in full. Summarize API, architecture and data flow in 3–5 sentences. Explicitly reconcile each sensitive capability with the claims baseline, even when justified. Give a one-sentence soundness assessment per unsafe block. Trace parser/deserializer input to panic sites. Sample tests and doctests against claims. Run `cargo tree` and note unexpected dependencies.
- **`high`**: Claim only when explicitly requested and completed. Make architecture, line-by-line and adversarial passes. Document unsafe invariants (validity, alignment, aliasing, lifetime, thread safety). Enumerate failure modes of public APIs taking untrusted input; check against state corruption and secret leaks. For cryptographic implementations check canonical serialization, determinism, constant-time handling where required, ambient state, and locale-dependent parsing on consensus paths. For FFI note applicable ASAN/MSAN/TSAN coverage and whether upstream CI runs it. Check trusted publishing, maintainer stability and recent account changes.

## Reconcile prior reviews and choose fields

After forming your own findings, query all versions with `cargo crev repo query review <crate>`; append `<version>` to narrow the query. Record prior review counts and versions (explicitly note if none), reviewer IDs and recognizable identities, depth, understanding, ratings, issues/advisories and key comments. Cite reviewer ID and comment line for agreements and gaps, including findings either review missed or could not verify. For each proposed field, say whether you changed it and why. Re-read substantially more negative reviews and consider lowering your own rating one step if disagreement remains; explain more positive reviews without raising yours to match. Flag related current findings from older advisories and cite the prior advisory ID when asking the user whether to add an issue.

- **Thoroughness**: Claim only the depth completed; downgrade incomplete work rather than call a scan `medium`.
- **Understanding**: Reflect actual comprehension; unresolved unsafe soundness caps it at `medium`. `high` needs explicit user confirmation.
- **Rating**: Start conservatively at `neutral`; use `positive` for a clean review with enough evidence (minor issues may remain), `neutral` for material caveats, `negative` for severe flaws, and `strong` only for exceptional, well-supported endorsements of trivial crates. Ask if calibration is unclear.
- Ask the user before adding concrete bugs or security problems as `issues` or `advisories`. Use those fields for dangerous findings, not `rating: dangerous`.

## Draft and validate

Write `target/crev/reviews/<crate>-<version>.proof.yaml`. Use the ID and URL on the `(current)` line of `cargo crev id current`. Copy the digest verbatim from `cargo crev crate digest -u <name> <version>`; do not compute it yourself.

```yaml
kind: package review
version: -1
date: "<RFC3339 timestamp>"
from:
  id-type: crev
  id: <current id>
  url: <current proofs URL>
package:
  source: "https://crates.io"
  name: <crate>
  version: <version>
  digest: <cargo crev digest output>
review:
  thoroughness: none|low|medium|high
  understanding: none|low|medium|high
  rating: negative|neutral|positive|strong
llm-agent:
  model: <precise model identifier or closest known public one>
  human-guided: false
comment: |
  <full report>
```

Include `llm-agent` in every draft. Add `model-version` there only if known. Only the user can change `human-guided` to true after personally verifying the review. Put approved issues/advisories before `comment`, which always comes last. Use the entire report as the comment unless a concrete constraint (e.g. the proof body limit of about 32 KB) requires compression. If compressed, disclose it on the first line with the reason and path to the intact report. Keep all coverage omissions explicit in the comment.

Run this exact dry round-trip for every draft:

```sh
cargo crev review \
  --import-unsigned-from target/crev/reviews/<crate>-<version>.proof.yaml \
  --no-store --no-edit --print-unsigned
```

Check that the round-trip succeeds, preserves the fields, and leaves the comment intact. Fix any problems and repeat the check before handoff.

## Hand off for user signing

Give the user the report path with a one-line outcome, the unsigned proof path, and the exact interactive command (no dry flags):

```sh
cargo crev review --import-unsigned-from target/crev/reviews/<crate>-<version>.proof.yaml
```

This command uses the current identity and opens the draft for the user to review before signing and storing. For batches, create executable `target/crev/sign-all.sh` at batch start with `#!/usr/bin/env bash` and `set -euo pipefail`. As reviews pass validation, add one `--import-unsigned-from <file>` argument per proof to a single `cargo crev review` invocation (or `cargo run -- crev review` for a local build). Remove only the corresponding arguments from the script once the user or a proof query confirms signing. Give the script path after each batch. Publishing via `cargo crev publish` is a separate user action.
