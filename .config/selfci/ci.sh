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

function job_vale() {
  local system
  system="$(nix eval --impure --raw --expr builtins.currentSystem)"
  run_step "Vale prose style" nix build -L ".#checks.${system}.vale"
}

function check_skill_word_limits() {
  local max_words=3000

  find skills .agents/skills -type f -name SKILL.md -print0 |
    (
      local failed=0
      local skill
      local words

      while IFS= read -r -d '' skill; do
        case "$skill" in
          skills/cargo-crev-review/SKILL.md)
            # Temporary exception tracked by Clank ticket 56is.
            continue
            ;;
        esac

        words="$(wc -w < "$skill")"
        if (( max_words < words )); then
          printf 'Skill exceeds %d words: %q (%d words)\n' "$max_words" "$skill" "$words" >&2
          failed=1
        fi
      done

      exit "$failed"
    )
}

function check_noninteractive_jj_squash_examples() {
  local skill="skills/dpc-jujutsu-workflow/SKILL.md"

  awk '
    /^[[:space:]]*jj squash([[:space:]]|$)/ &&
    /--into([[:space:]]|$)/ &&
    $0 !~ /(^|[[:space:]])-m([[:space:]]|$)/ &&
    $0 !~ /(^|[[:space:]])-u([[:space:]]|$)/ &&
    $0 !~ /(^|[[:space:]])-k([[:space:]]|$)/ {
      print "Bare jj squash --into example: " $0 > "/dev/stderr"
      failed = 1
    }
    END { exit failed }
  ' "$skill"
}

function job_skill_hygiene() {
  run_step "skill word limits" check_skill_word_limits
  run_step "noninteractive Jujutsu squash examples" check_noninteractive_jj_squash_examples
}

case "${SELFCI_JOB_NAME}" in
  main)
    selfci job start "flake"
    selfci job start "packages"
    selfci job start "vale"
    selfci job start "skill-hygiene"
    selfci job wait "flake"
    selfci job wait "packages"
    selfci job wait "vale"
    selfci job wait "skill-hygiene"
    ;;
  flake)
    job_flake
    ;;
  packages)
    job_packages
    ;;
  vale)
    job_vale
    ;;
  skill-hygiene)
    job_skill_hygiene
    ;;
  *)
    echo "Unknown job: ${SELFCI_JOB_NAME}" >&2
    exit 1
    ;;
esac
