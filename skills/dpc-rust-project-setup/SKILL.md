---
name: dpc-rust-project-setup
description: Use when asked to add, repair, or standardize dpc's Rust project infrastructure, especially flakebox, selfci, treefmt, direnv, or related Nix tooling.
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
- **crane** (via flakebox) for Rust builds with caching
- **just** for task running

## Reference Projects

- [dpc/rostra](https://github.com/dpc/rostra) - Full-featured example with all patterns
- [dpc/bfte](https://github.com/dpc/bfte) - Another example project

## flake.nix Structure

```nix
{
  description = "Project Name";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
    flake-utils.url = "github:numtide/flake-utils";
    flakebox.url = "github:rustshop/flakebox";
  };

  outputs = { self, nixpkgs, flake-utils, flakebox }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = nixpkgs.legacyPackages.${system};
        projectName = "myproject";

        flakeboxLib = flakebox.lib.mkLib pkgs {
          config = {
            github.ci.buildOutputs = [ ".#ci.${projectName}" ];
            just.importPaths = [ "justfile.custom.just" ];
            just.rules.watch.enable = false;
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

        buildSrc = flakeboxLib.filterSubPaths {
          root = builtins.path {
            name = projectName;
            path = ./.;
          };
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

            # For each additional terminal gate not consumed as cargoArtifacts:
            # doInstallCargoArtifacts = false; keep it enabled for intermediates.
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
          packages = [ pkgs.taplo ];
        };
      }
    );
}
```

## Crane Cargo Artifact Exports

Export Cargo target archives only from reusable intermediate derivations whose output is actually passed as `cargoArtifacts` to a downstream derivation. For example, keep artifact installation enabled for `workspaceDeps` and `workspace` above because later builds consume them. Apply the same rule to coverage intermediates such as `workspaceDepsCcov` and `workspaceCcov`.

Set `doInstallCargoArtifacts = false` on terminal `cargoNextest` and `cargoClippy` gates, as shown above. Do the same for other terminal custom Crane derivations unless a documented downstream Cargo consumer needs their target archive. This setting does not remove meaningful explicit outputs such as reports, LCOV files, or packages.

Also set `cargoArtifacts = null` on analysis-only derivations that compile nothing and need only source plus an explicit input such as LCOV. Otherwise, `mkCargoDerivation` can create and unpack dependency artifacts even though the tool does not use compiled target state:

```nix
crapReport = craneLib.mkCargoDerivation {
  cargoArtifacts = null;
  buildPhaseCargoCommand = ''
    test -s ${testsCcov}/lcov.info
    mkdir -p $out
    ${cargoCrap}/bin/cargo-crap \
      --workspace \
      --lcov ${testsCcov}/lcov.info \
      --format markdown \
      --output $out/cargo-crap.md
  '';
  doInstallCargoArtifacts = false;
};
```

Keep `cargoArtifacts` on test and coverage producers that compile or use instrumented target state, including stages that run `cargo llvm-cov report`. Their artifacts are consumed; only their terminal consumers such as the cargo-crap report above should use `null`. Explicit reports and LCOV outputs remain intact.

Without this setting, Crane can compress a large target tree into an unused `target.tar.zst`. That wastes build time and Nix store space, and artifact-only gate outputs can become nondeterministic even though the gate itself passed.

Before changing an existing pipeline, inspect the evaluated derivation graph and confirm which outputs are passed downstream as `cargoArtifacts`; do not disable exports based only on derivation names. Afterward, build the relevant outputs and inspect their contents, direct output sizes, and closure sizes to verify that reusable intermediates still contain their archives and terminal gates contain only their intended results.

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
}

function job_cargo() {
    selfci step start "Cargo.lock up-to-date"
    if ! cargo update --workspace --locked -q; then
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

## Direnv Integration

Create `.envrc` to enable automatic Nix dev shell activation via direnv:

```
use flake
```

Add `/.direnv` and `/result` to `.gitignore` (direnv cache and nix build output symlink).

## Cargo CI Profile

Flakebox/crane uses a `ci` cargo profile. Add this to `Cargo.toml`:

```toml
[profile.ci]
debug = "line-tables-only"
incremental = false
inherits = "dev"
lto = "off"
```

## Treefmt Configuration

Create `.treefmt.toml`:

```toml
[formatter.nix]
command = "nixfmt"
includes = ["*.nix"]

[formatter.rust]
command = "rustfmt"
options = ["--edition", "2024"]
includes = ["*.rs"]

[formatter.toml]
command = "taplo"
options = ["format"]
includes = ["*.toml"]
```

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

## Test CI Requirements

For the `tests` derivation:

- Always pass `--workspace` to nextest in CI (`cargoNextestExtraArgs = "--workspace";`).
- Set `doInstallCargoArtifacts = false`; the terminal test gate must not export an unused Cargo target archive.
- Suppress useless nextest progress output through user config `~/.config/nextest/config.toml` with `[ui] show-progress = "none"`; repository `.config/nextest.toml` cannot set UI options.
- Set `env.RUSTDOCFLAGS = "-D warnings";` in the shared `craneLib` override so rustdoc warnings fail CI/builds.
- Never use flags or settings that make missing tests pass, skip tests, cancel tests, or otherwise hide that no tests ran.
- After setup or repair, run `nix build -L .#ci.tests` and inspect the log to confirm real tests are discovered and executed.

## Verification

After setup, first verify tests directly and confirm they actually run:

```bash
nix build -L .#ci.tests
```

Then verify the full local CI:

```bash
nix develop -c selfci check
```

## AI Usage Disclosure

Add the following at the bottom of `README.md`:

```markdown
## AI usage disclosure

[I use LLMs when working on my projects.](https://dpc.pw/posts/personal-ai-usage-disclosure/)
```

## Key Files Checklist

- [ ] `flake.nix` - with flakebox and CI outputs (dev shell includes `pkgs.taplo`)
- [ ] `.treefmt.toml` - formatting config (Nix + Rust + TOML)
- [ ] `.taplo.toml` - taplo config with Cargo.toml-aware sorting rules
- [ ] `.config/selfci/ci.yaml` - selfci main config
- [ ] `.config/selfci/ci.sh` - CI script (executable)
- [ ] `.config/selfci/.gitignore` - ignores local.yaml
- [ ] `.config/selfci/local.yaml` - local overrides template
- [ ] `.envrc` - direnv integration (`use flake`)
- [ ] `.gitignore` - includes `/.direnv` and `/result`
- [ ] `Cargo.lock` - up-to-date
- [ ] `[profile.ci]` in `Cargo.toml` - required by flakebox/crane CI builds
- [ ] Terminal test, Clippy, and custom Crane gates disable unused Cargo artifact exports
- [ ] Analysis-only gates such as cargo-crap set `cargoArtifacts = null`
- [ ] Reusable Crane intermediates still export artifacts when passed downstream as `cargoArtifacts`
- [ ] Evaluated Cargo artifact consumers and built output contents, direct sizes, and closure sizes were inspected
