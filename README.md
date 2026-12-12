# dpc-public-skills

These are my personal agentic skills. I am actively developing and refining them to capture the engineering workflows, review methods, and conventions that I want coding agents to follow. They are opinionated and may change as I learn what works.


## Multipart Review

The Multipart Review skills provide thorough code review without asking one reviewer to evaluate every concern at once. A coordinating reviewer examines the change, selects the relevant focused reviews, delegates them to independent reviewers, and tracks their findings through resolution.

- [`multipart-review-common`](skills/multipart-review-common/SKILL.md) defines the overall review process and shared rules.
- [`multipart-review-coordination`](skills/multipart-review-coordination/SKILL.md) triages changes, selects review roles, delegates work, and consolidates results.
- [`multipart-review-architecture`](skills/multipart-review-architecture/SKILL.md) checks boundaries, APIs, ownership, dependencies, and data flow.
- [`multipart-review-judgment`](skills/multipart-review-judgment/SKILL.md) challenges significant choices and searches for simpler or more proportionate alternatives.
- [`multipart-review-maintainability`](skills/multipart-review-maintainability/SKILL.md) checks clarity, test quality, documentation, and long-term changeability.
- [`multipart-review-reliability`](skills/multipart-review-reliability/SKILL.md) checks production correctness, security, concurrency, resource use, and operational risks.
- [`multipart-review-skills`](skills/multipart-review-skills/SKILL.md) reviews agentic skills and their directly supporting resources.
- [`multipart-review-prose`](skills/multipart-review-prose/SKILL.md) reviews changed human-facing prose for filler and formulaic patterns, without rewriting unrelated text or in-code documentation.
- [`multipart-review-rust-style`](skills/multipart-review-rust-style/SKILL.md) checks substantial Rust changes for idiomatic structure, type shape, and local consistency.
- [`multipart-review-javascript-typescript-style`](skills/multipart-review-javascript-typescript-style/SKILL.md) checks substantial JavaScript and TypeScript changes for general-purpose idioms, local API shape, and type contracts. It excludes framework-specific rules.


## Linked Specs

The Linked Specs skills maintain important project knowledge as small Markdown records linked to the code, tests, and other records they govern. The system distinguishes architecture, user-requested gates, requirements, and distributed behavioral contracts while deliberately avoiding general-purpose documentation bloat.

- [`linked-specs`](skills/linked-specs/SKILL.md) defines the core record model and how agents discover and use records.
- [`linked-specs-updating`](skills/linked-specs-updating/SKILL.md) governs creating, changing, moving, and deleting records.
- [`linked-specs-review`](skills/linked-specs-review/SKILL.md) checks records and governed code for drift, contradictions, and unjustified changes.
- [`linked-specs-bootstrapping`](skills/linked-specs-bootstrapping/SKILL.md) introduces a small, coherent initial record set to an existing project.
- [`linked-specs-grooming`](skills/linked-specs-grooming/SKILL.md) samples an established corpus and removes redundant or low-value material.
- [`linked-specs-claims`](skills/linked-specs-claims/SKILL.md) records concise, load-bearing project properties that ordinary work must preserve.
- [`linked-specs-claims-verification`](skills/linked-specs-claims-verification/SKILL.md) maintains claim proofs and durable falsifications, and guides fresh independent verification.


## Rust project management

These skills encode how I set up, maintain, and audit Rust projects. They favor reproducible Nix-based tooling, local-first CI, and explicit review of third-party dependencies.

- [`dpc-rust-project-setup`](skills/dpc-rust-project-setup/SKILL.md) sets up or repairs project infrastructure built around flakebox, Nix, selfci, treefmt, crane, and `just`.
- [`selfci-rust-setup`](skills/selfci-rust-setup/SKILL.md) creates selfci configuration whose local jobs build, lint, format, and test a Nix-based Rust project.
- [`cargo-crev-review`](skills/cargo-crev-review/SKILL.md) guides an independent audit of one crate version and prepares an unsigned `cargo-crev` review proof for the user to inspect and sign.


## Misc

These skills cover useful workflows that do not belong to the larger systems above.

- [`dpc-jujutsu-workflow`](skills/dpc-jujutsu-workflow/SKILL.md) describes my push-out workflow for making and organizing changes in Jujutsu repositories.
- [`dpc-rust-distilled-diff`](skills/dpc-rust-distilled-diff/SKILL.md) reduces a Rust diff to its essential context for faster review, handoff, or orientation while preserving the original diff as the source of detail.
- [`callpath-outline`](skills/callpath-outline/SKILL.md) explains a selected code path as a concise, indented outline of source-level calls.
- [`agents-project-status`](skills/agents-project-status/SKILL.md) explains how to use `AGENTS.project-status.md` to record project context and guide engineering decisions.
- [`maintenance-tracking`](skills/maintenance-tracking/SKILL.md) creates a deliberately simple, hand-edited `MAINTENANCE.md` for recurring project tasks.


## Contact

**Preferred:** [Tau Zulip chat](https://tauofunix.zulipchat.com)

- [Discord server](https://discord.gg/zens2jjA3U)
- [`#support:dpc.pw` Matrix channel](https://matrix.to/#/#support:dpc.pw)
- [Rostra p2p social network profile](https://rostra.me/profile/rse1okfyp4yj75i6riwbz86mpmbgna3f7qr66aj1njceqoigjabegy)


## License

Except for the third-party material noted below, to the extent possible under law, I have dedicated all copyright and related and neighboring rights in this repository to the public domain under [CC0 1.0 Universal](LICENSE). You may copy, modify, share, and use that CC0 material for any purpose, including commercially, without asking permission or providing attribution.

[`multipart-review-prose`](skills/multipart-review-prose/SKILL.md) includes an adaptation of Hardik Pandya's *Stop Slop* and its reference files under the [MIT license](skills/multipart-review-prose/LICENSE). Retain that copyright and permission notice when redistributing this material; see its [provenance notes](skills/multipart-review-prose/UPSTREAM.md).

CC0 does not affect patent or trademark rights. See the [Creative Commons summary](https://creativecommons.org/publicdomain/zero/1.0/) for a readable explanation and [`LICENSE`](LICENSE) for the complete legal code.


## Installation and Nix packaging

See [`README.nix.md`](README.nix.md) for Nix build, packaging, and installation instructions.
