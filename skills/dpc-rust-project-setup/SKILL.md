---
name: dpc-rust-project-setup
description: Use when asked to add, repair, or standardize dpc's Rust project infrastructure, especially flakebox, SelfCI, Rust CI checks, treefmt, or direnv.
user-invocable: true
editor-notes: |
  This skill is intentionally dpc-specific. It documents how dpc sets up Rust projects, so the normal restrictions on personal setup conventions and mentioning dpc do not apply.
  Keep this exception narrow: dpc-specific wording is acceptable only for the Rust project setup conventions covered by this skill.
---

# dpc's Rust Project Setup

This whole skill is about how dpc sets up his Rust projects. It intentionally documents dpc-specific infrastructure conventions.

This skill covers the standard infrastructure setup for dpc's Rust projects using Nix, flakebox, and selfci.

## Activation

Use this skill when bootstrapping or repairing repository infrastructure for one of dpc's Rust projects.

If the task changes Cargo dependencies, also read `dpc-rust-crate-preferences` first.

## Related Skills

- `dpc-rust-crate-preferences` - Read first when dependency choices are part of the task.
- `dpc-jujutsu-workflow` - Read first before any VCS operation in repositories with `.jj/`.

## Overview

dpc's Rust projects typically use:

- **Nix Flakes** with **flakebox** for reproducible builds and dev environments
- **selfci** for local-first CI
- **treefmt** for unified formatting
- **Vale** for prose and documentation style checks
- **crane** (via flakebox) for Rust builds with caching
- **just** for task running

## Project License

For new projects, use the Mozilla Public License 2.0 (SPDX: `MPL-2.0`) unless explicitly specified otherwise.

## Reference Projects

- [dpc/rostra](https://github.com/dpc/rostra) - Full-featured example with all patterns
- [dpc/bfte](https://github.com/dpc/bfte) - Another example project

## flake.nix Structure

```nix
{
  description = "Project Name";

  inputs = {
    advisory-db = {
      url = "github:rustsec/advisory-db";
      flake = false;
    };
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
    flake-utils.url = "github:numtide/flake-utils";
    flakebox.url = "github:rustshop/flakebox";
  };

  outputs = { self, nixpkgs, flake-utils, flakebox, advisory-db }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        projectName = "myproject";

        flakeboxLib = flakebox.lib.mkLib pkgs {
          config = {
            github.ci.buildOutputs = [ ".#ci.${projectName}" ];
            just.importPaths = [ "justfile.custom.just" ];
            just.rules.watch.enable = false;
            vale.enable = true;
            toolchain.components = [
              "rustc"
              "cargo"
              "clippy"
              "rust-analyzer"
              "rust-src"
              "rustfmt"
            ];
          };
        };

        # needs to include all source files relevant for building
        buildPaths = [
          "Cargo.toml"
          "Cargo.lock"
          "crates"
        ];

        buildSrc = flakeboxLib.source.fromPaths {
          root = ./.;
          paths = buildPaths;
        };

        multiBuild = (flakeboxLib.craneMultiBuild { }) (
          craneLib':
          let
            craneLib = craneLib'.overrideArgs {
              pname = projectName;
              src = buildSrc;
              nativeBuildInputs = [ ];
              env.RUSTDOCFLAGS = "-D warnings";
            };
          in
          rec {
            # CI targets - accessible as .#ci.* via legacyPackages
            workspaceDeps = craneLib.buildWorkspaceDepsOnly { };

            workspace = craneLib.buildWorkspace {
              cargoArtifacts = workspaceDeps;
            };

            # Terminal gates do not need reusable target archives.
            tests = craneLib.cargoNextest {
              cargoArtifacts = workspace;
              cargoNextestExtraArgs = "--workspace";
              doInstallCargoArtifacts = false;
            };

            clippy = craneLib.cargoClippy {
              cargoArtifacts = workspaceDeps;
              doInstallCargoArtifacts = false;
            };

            cargoFmt = craneLib.cargoFmt { };

            cargoDeny = craneLib.cargoDeny {
              cargoDenyExtraArgs = "--frozen";
              cargoDenyChecks = "bans sources";
              # Keep the shared source and vendor inputs.
              preBuild = ''
                cp ${./deny.toml} deny.toml
              '';
            };

            cargoAudit =
              let
                locks = [
                  "Cargo.lock"
                  # List each maintained independent Cargo.lock here.
                ];
              in
              pkgs.runCommand "${projectName}-cargo-audit" { } ''
                mkdir -p .cargo
                printf '[yanked]\nenabled = false\n' > .cargo/audit.toml
                failed=0
                ${pkgs.lib.concatMapStringsSep "\n" (lock: ''
                  echo "Auditing ${lock}"
                  ${pkgs.cargo-audit}/bin/cargo-audit audit --deny warnings --no-fetch \
                    --db ${advisory-db} --file ${./. + "/${lock}"} || failed=1
                '') locks}
                test "$failed" = 0
                touch "$out"
              '';

            # Main package
            ${projectName} = craneLib.buildPackage {
              cargoArtifacts = workspaceDeps;
            };
          }
        );

        # Standalone treefmt check (covers Rust + Nix + TOML formatting)
        treefmt =
          pkgs.runCommand "treefmt-check"
            {
              nativeBuildInputs = [
                pkgs.treefmt
                pkgs.nixfmt-rfc-style
                pkgs.rustfmt
                pkgs.taplo
              ];
              src = self;
            }
            ''
              cp -r $src work && chmod -R u+w work
              cd work
              treefmt --ci
              touch $out
            '';
      in
      {
        packages = {
          treefmt = treefmt;
          default = multiBuild.${projectName};
        };
        legacyPackages = multiBuild;

        devShells = flakeboxLib.mkShells {
          packages = [
            pkgs.taplo
            pkgs.cargo-machete
            pkgs.shellcheck
            pkgs.coreutils
            pkgs.jq
          ];
        };
      }
    );
}
```

## Crane Cargo Artifact Exports

- Before editing a pipeline, inspect its evaluated graph to identify which
  outputs are passed downstream as `cargoArtifacts`.
- Keep a non-null `cargoArtifacts` input on test and coverage stages that
  compile or consume target state, including `cargo llvm-cov report`. Export
  their target archive only when a downstream derivation consumes it, as with
  reusable workspace and coverage intermediates.
- Set `doInstallCargoArtifacts = false` on terminal Nextest, Clippy, and custom
  gates. For analysis-only gates that do not need compiled target state, such as
  cargo-crap reading LCOV, also set `cargoArtifacts = null`. Explicit reports,
  LCOV files, and packages remain unaffected.
- Unused archives waste build and store resources and can make otherwise-passing
  gate outputs nondeterministic.
- Afterward, build the affected outputs and inspect their contents, direct
  sizes, and closure sizes. Reusable intermediates should contain
  `target.tar.zst`; terminal gates should contain only their intended results.

## Nextest Setup

Nextest progress display is user configuration, not repository configuration. To suppress progress output for all plain `cargo nextest run` invocations, create `~/.config/nextest/config.toml`:

```toml
[ui]
show-progress = "none"
```

Do not put `show-progress` in `.config/nextest.toml`; repository config does not support UI settings and nextest will warn about unknown keys.


## SelfCI Setup

Create the `.config/selfci/` directory by running `selfci init`, then customize the files
to contain:

### ci.yaml

```yaml
job:
  clone-mode: partial
  command: ./.config/selfci/ci.sh

mq:
  base-branch: master
  merge-style: rebase
```

### ci.sh (must be executable)

```bash
#!/usr/bin/env bash
set -eou pipefail

function job_lint() {
  selfci step start "cargo fmt"
  if ! nix build -L .#ci.cargoFmt ; then
    selfci step fail
  fi

  selfci step start "treefmt"
  if ! nix build -L .#treefmt ; then
    selfci step fail
  fi

  selfci step start "Vale"
  if ! just vale; then
    selfci step fail
  fi

  # Add other maintained shell scripts to this list.
  selfci step start "maintained shell scripts"
  if ! shellcheck .config/selfci/ci.sh; then
    selfci step fail
  fi
}

function job_cargo() {
    selfci step start "Cargo.lock up-to-date"
    if ! cargo update --workspace --locked -q; then
      selfci step fail
    fi

  selfci step start "unused dependencies"
  if ! cargo machete; then
    selfci step fail
  fi

  selfci step start "dependency policy"
  if ! nix build --no-link -L .#ci.cargoDeny; then
    selfci step fail
  fi

    selfci step start "build"
    nix build -L .#ci.workspace

    selfci step start "clippy"
    if ! nix build -L .#ci.clippy ; then
      selfci step fail
    fi

    selfci step start "nextest"
    if ! nix build -L .#ci.tests ; then
      selfci step fail
    fi

    # For projects without hard SelfCI deadlines; see the RustSec instructions below.
    selfci step start "fresh RustSec audit"
    if ! timeout -k 5s 60s just audit-latest; then
      echo "RustSec audit reported findings or could not complete; see log above" >&2
      selfci step fail --ignore
    fi
}

case "$SELFCI_JOB_NAME" in
  main)
    selfci job start "lint"
    selfci job start "cargo"
    ;;
  cargo)
    job_cargo
    ;;
  lint)
    job_lint
    ;;
  *)
    echo "Unknown job: $SELFCI_JOB_NAME"
    exit 1
esac
```

### .gitignore

```
local.yaml
```

### local.yaml (template for local overrides)

```yaml
# Local overrides - not checked into Git
# mq:
#   pre-start:
#     command: 'echo "Pre-start"'
#   post-merge:
#     command: 'echo "Merged"'
```

### Workflow and Dependency Checks

- **`actionlint`:** If the repository has GitHub Actions workflows, add
  `pkgs.actionlint` to the shell and run `actionlint` as a required lint step.
  Keep its default checks, including linting inline shell.
- **`shellcheck`:** List the maintained scripts to check, including those
  without a file extension. Exclude generated files and test fixtures. While
  you fix existing findings, report them with `selfci step fail --ignore`.
  Make the step required once the selected scripts pass.
- **cargo-machete:** Require `cargo machete` without `--with-metadata`. Check
  feature-gated uses, generated code, macros, and intentional linkage before
  removing a dependency. For each confirmed false positive, add only that
  dependency to `ignored` in the affected package's
  `[package.metadata.cargo-machete]` and explain in a comment why the package
  needs it.
- **cargo-deny:** Require an explicit policy for the project. For a
  crates.io-only workspace, start with the root `deny.toml` below. Allow only
  the Git sources and registries the project uses. Add bans for crates the
  project prohibits. Enable the `licenses` check only if the project has
  agreed on a distribution policy. The example checks all features and leaves
  advisory scanning off. If the combined feature graph does not represent
  the project, check each supported feature set explicitly.

```toml
[graph]
all-features = true

[bans]
multiple-versions = "warn"
wildcards = "allow"

[sources]
unknown-registry = "deny"
unknown-git = "deny"
allow-registry = ["https://github.com/rust-lang/crates.io-index"]
allow-git = []
```

Keep Cargo manifests, lock files, configuration that affects metadata, and
files Cargo needs to discover targets in `buildSrc`. Reuse `buildSrc` and copy
the policy in the check's `preBuild` to avoid a second workspace snapshot.
Run Crane's `cargoDeny` offline with the shared vendor directory and no build
artifacts. The example checks the root workspace. Add checks for independent
Cargo workspaces if the policy should cover them.

Run these checks in the existing lint and cargo jobs. Measure the overhead
before adding a separate parallel job.

### RustSec Advisory Check

Add a non-blocking `cargo-audit` step to SelfCI. Scan the root `Cargo.lock`
and the `Cargo.lock` of every maintained independent workspace offline
against the supplied RustSec database. Skip yanked-release checks. Keep
the audit derivation independent of the workspace build, vendor tree,
and Cargo artifacts.

Pin `advisory-db` in the committed `flake.lock` and replay the audit with
`nix build -L --no-link .#ci.cargoAudit`. For CI, add this recipe to
`justfile.custom.just`. Refresh only the database, bound the refresh with a
timeout, write the result to a temporary `flake.lock`, and log the revision.
Leave the committed `flake.lock` unchanged.

```just
audit-latest:
    #!/usr/bin/env bash
    set -euo pipefail
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    if ! timeout -k 2s 20s nix flake update advisory-db --output-lock-file "$tmp/flake.lock"; then
      echo "RustSec refresh failed; fresh audit unavailable" >&2
      exit 1
    fi
    jq -er '"RustSec snapshot: " + .nodes["advisory-db"].locked.rev' "$tmp/flake.lock"
    nix build -L --no-link --reference-lock-file "$tmp/flake.lock" --no-update-lock-file .#ci.cargoAudit
```

Use `--deny warnings` to fail the derivation on findings and avoid caching a
success that could hide warnings on later runs. Keep `-L` to show the output
in the SelfCI step log. Report findings, refresh failures, and timeouts as
ignored failures so they stay visible without blocking merges. To see the
findings locally, run `selfci check --print-output` or `just audit-latest`.
If the refresh fails, report that a fresh audit is unavailable rather than
running the pinned audit in its place.

The example assumes no hard SelfCI deadlines. With hard step, job, or run
limits, budget the audit timeout, kill grace, and enough time to report the
result before the earliest applicable limit. If you cannot guarantee that
budget, leave the audit out of the deadline-bound path and run
`just audit-latest` separately instead. A SelfCI hard timeout can fail the
job before the script can report an ignored failure.

## Direnv Integration

Create `.envrc` to enable automatic Nix dev shell activation via direnv:

```
use flake
```

Add `/.direnv` and `/result` to `.gitignore` (direnv cache and nix build output symlink).

## Cargo CI Profile

Flakebox/crane uses a `ci` cargo profile. Disable debug information by default
for both development and CI builds:

```toml
[profile.dev]
debug = false

[profile.dev.package."*"]
# Keep dependencies without debug information if the workspace profile is
# changed to "line-tables-only" for more useful workspace panic traces.
debug = false

[profile.ci]
debug = false
incremental = false
inherits = "dev"
lto = "off"

[profile.ci.package."*"]
# Keep dependencies without debug information if the workspace profile is
# changed to "line-tables-only" for more useful workspace panic traces.
debug = false
```

The package overrides are intentionally redundant with the defaults. They
preserve dependency `debug = false` if a project later changes the workspace
profile to `debug = "line-tables-only"`. Cargo cannot strip only dependency
symbols after linking; `strip = "symbols"` applies to final artifacts.

Read [debug-profiles.md](debug-profiles.md) for measured artifact sizes,
representative panic backtraces, and the practical profile combinations.

## Treefmt Configuration

Create `.treefmt.toml`:

```toml
[formatter.nix]
command = "nixfmt"
includes = ["*.nix"]

[formatter.rust]
command = "rustfmt"
options = ["--edition", "2024", "--config", "skip_children=true"]
includes = ["*.rs"]

[formatter.toml]
command = "taplo"
options = ["format"]
includes = ["*.toml"]
```

When treefmt selects every Rust file, `skip_children=true` prevents rustfmt
from formatting modules both recursively and separately. Set this option on
the treefmt formatter rather than in `.rustfmt.toml`, so other rustfmt
invocations retain their normal behavior. treefmt-nix already sets this option
for its built-in rustfmt formatter; do not duplicate it there.

## Taplo Configuration

Create `.taplo.toml` to enable Cargo.toml sorting (alphabetize dependencies,
features, and workspace members) while preserving Cargo's conventional key
order inside `[package]` and per-target tables:

```toml
# `.rustfmt.toml` is flakebox-generated and read-only — taplo would fail
# trying to rewrite it.
exclude = [".rustfmt.toml"]

[formatting]
reorder_arrays = true
reorder_keys = true

# Cargo.toml: keep the conventional key order inside [package] and
# per-target tables (Cargo's idiomatic order: name, version, edition,
# authors, ...). Sort everything else — dependencies, features, etc.
[[rule]]
include = ["**/Cargo.toml"]
keys = ["bench", "bin", "example", "lib", "package", "test"]
formatting.reorder_keys = false
```

## Vale setup

Enable Vale in every new project with `vale.enable = true`. Flakebox adds Vale
to development shells, a `just vale` recipe, and the pre-commit hook; both lint
only Git-tracked Markdown files. Run `just vale` from the selfci lint job so CI
enforces the same check as local development and the hook.

Create `.vale.ini` and a project vocabulary. Start with Vale's built-in style at
suggestion level, then add established project terms to the vocabulary instead
of disabling a style:

```ini
MinAlertLevel = suggestion
StylesPath = .vale/styles
Vocab = MyProject

[*.md]
BasedOnStyles = Vale
```

Store accepted project terms in
`.vale/styles/config/vocabularies/MyProject/accept.txt`. Prefer precise,
case-tolerant entries for technical terms when case is not semantically
significant. Keep `Vale.Terms` enabled; correct product capitalization and
other terminology in prose rather than broadly suppressing that style.

## Test CI Requirements

For the `tests` derivation:

- Always pass `--workspace` to nextest in CI (`cargoNextestExtraArgs = "--workspace";`).
- Suppress useless nextest progress output through user config `~/.config/nextest/config.toml` with `[ui] show-progress = "none"`; repository `.config/nextest.toml` cannot set UI options.
- Set `env.RUSTDOCFLAGS = "-D warnings";` in the shared `craneLib` override so rustdoc warnings fail CI/builds.
- Never use flags or settings that make missing tests pass, skip tests, cancel tests, or otherwise hide that no tests ran.
- After setup or repair, run `nix build -L .#ci.tests` and inspect the log to confirm real tests are discovered and executed.

## Verification

After setup, first verify tests directly and confirm they actually run:

```bash
nix build -L .#ci.tests
```

Run the added checks. Introduce a known unused dependency and confirm that
the `unused dependencies` step fails. Introduce a deliberate policy violation
and confirm that the `dependency policy` step fails. Restore the passing baseline.
Build `.#ci.cargoDeny` and check that it reuses the workspace source and vendor
inputs without compiling the workspace or exporting a target archive.

Run `just audit-latest` and confirm it logs the database revision, scans
all configured `Cargo.lock` files, and leaves `flake.lock` unchanged. Test
with a scratch `Cargo.lock` containing a dependency with a known advisory. Confirm that
the step log shows the finding, SelfCI marks the step as an ignored failure
rather than a pass, and the job still passes.

Then verify the full local CI:

```bash
nix develop -c selfci check
```

## AI Usage Disclosure

Add the following at the bottom of `README.md`:

```markdown
## AI usage disclosure

[I use LLMs when working on my projects.](https://dpc.pw/posts/he-went-to-the-slop-side/)
```

## Key Files Checklist

- [ ] `flake.nix` - with flakebox and CI outputs (dev shell includes `pkgs.taplo`)
- [ ] `.vale.ini` and `.vale/styles/config/vocabularies/<project>/accept.txt` - Vale configuration and project vocabulary
- [ ] `.treefmt.toml` - formatting config (Nix + Rust + TOML)
- [ ] `.taplo.toml` - taplo config with Cargo.toml-aware sorting rules
- [ ] `.config/selfci/ci.yaml` - selfci main config
- [ ] `.config/selfci/ci.sh` - CI script (executable)
- [ ] `.config/selfci/.gitignore` - ignores local.yaml
- [ ] `.config/selfci/local.yaml` - local overrides template
- [ ] `.envrc` - direnv integration (`use flake`)
- [ ] `.gitignore` - includes `/.direnv` and `/result`
- [ ] `Cargo.lock` - up-to-date
- [ ] `deny.toml` - explicit policy checked offline against the shared source
- [ ] Non-blocking RustSec audit with visible findings and a pinned replay
- [ ] Required `cargo machete`, required `actionlint` where GitHub Actions workflows exist, and scoped `shellcheck`
- [ ] `[profile.dev]` and `[profile.ci]` in `Cargo.toml` - debug information disabled by default, with explicit dependency overrides
- [ ] Only reusable Crane intermediates export artifacts; analysis-only gates use `cargoArtifacts = null`
- [ ] Evaluated artifact consumers and built output contents and sizes were inspected
