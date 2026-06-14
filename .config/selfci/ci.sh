#!/usr/bin/env bash
set -eou pipefail

function run_step() {
  local name="$1"
  shift

  selfci step start "$name"
  if ! "$@"; then
    selfci step fail
  fi
}

function job_flake() {
  run_step "flake check evaluation" nix flake check --no-build
}

function job_packages() {
  run_step "skills package" nix build -L .#skills
  run_step "installer package" nix build -L .#install
}

case "${SELFCI_JOB_NAME}" in
  main)
    selfci job start "flake"
    selfci job start "packages"
    selfci job wait "flake"
    selfci job wait "packages"
    ;;
  flake)
    job_flake
    ;;
  packages)
    job_packages
    ;;
  *)
    echo "Unknown job: ${SELFCI_JOB_NAME}" >&2
    exit 1
    ;;
esac
