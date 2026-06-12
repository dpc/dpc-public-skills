---
name: selfci-rust-setup
description: Set up selfci (local-first CI) for a Rust project with Nix. Creates ci.yaml, ci.sh, and local.yaml configuration.
disable-model-invocation: true
user-invocable: true
---

# Set Up SelfCI for Rust Project

Set up selfci configuration for this Rust project. SelfCI is a local-first CI system that runs checks locally rather than relying on cloud CI platforms.

## Overview

SelfCI uses:

- `.config/selfci/ci.yaml` - Main configuration (checked into git)
- `.config/selfci/ci.sh` - CI script with job definitions (checked into git)
- `.config/selfci/local.yaml` - Local overrides (gitignored)
- `.config/selfci/.gitignore` - Ignores local.yaml

## Setup Steps

1. Create the `.config/selfci/` directory if it doesn't exist

2. Create `ci.yaml` with:

```yaml
job:
  clone-mode: partial
  command: ./.config/selfci/ci.sh

mq:
  base-branch: master
  merge-style: rebase
```

3. Create `ci.sh` as executable bash script with:
   - A `main` job that spawns parallel jobs using `selfci job start "<job-name>"`
   - A `lint` job: `cargo fmt` via `nix build .#ci.cargoFmt`, then `treefmt` via `nix build .#treefmt`
   - A `cargo` job using `nix build .#ci.*` targets for build, clippy, and tests
   - Use `selfci step start "<step-name>"` and `selfci step fail` for tracking
   - Case statement dispatching on `$SELFCI_JOB_NAME`

4. Create `local.yaml` with commented examples for hooks (pre-start, post-start, pre-clone, post-clone, pre-merge, post-merge)

5. Create `.gitignore` containing `local.yaml`

## CI Script Pattern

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
  selfci step start "cargo.lock up to date"
  if ! cargo update --workspace --locked -q; then
    selfci step fail
  fi

  # Build first - no point continuing if it fails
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

## Flake Prerequisites

The lint job requires two flake outputs. See `dpc-rust-project-setup` for the full template.

1. **`cargoFmt`** inside `multiBuild` (accessible as `.#ci.cargoFmt` via `legacyPackages`):
   - Add `"rustfmt"` to `toolchain.components` in the flakebox config
   - Add `cargoFmt = craneLib.cargoFmt { };` inside the `multiBuild` function

2. **`treefmt`** as a standalone derivation exposed as `packages.treefmt`:

```nix
treefmt =
  pkgs.runCommand "treefmt-check"
    {
      nativeBuildInputs = [
        pkgs.treefmt
        pkgs.nixfmt-rfc-style
        pkgs.rustfmt
      ];
      src = self;
    }
    ''
      cp -r $src work && chmod -R u+w work
      cd work
      treefmt --ci
      touch $out
    '';
```

Wire into `packages.treefmt = treefmt;` (top-level, not nested under `ci`).

## After Setup

Run `selfci check` to verify the CI passes locally before committing.
