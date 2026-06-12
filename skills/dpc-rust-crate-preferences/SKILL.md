---
name: dpc-rust-crate-preferences
description: Check dpc's preferred Rust crates and replacements. Use before adding, removing, or changing Cargo dependencies.
user-invocable: true
---

# dpc's Rust Crate Preferences

Check this list before adding, removing, or changing Cargo dependencies.

## Activation

Use this skill whenever dependency choices are part of the task. Prefer these crates unless existing project conventions or technical constraints point elsewhere.

## Related Skills

- `dpc-rust-project-setup` - Use when the task also changes project infrastructure.

## Preferred Crates

- `axum` - HTTP routing and request handling
- `bincode` - binary serialization/deserialization
- `bon` - builder pattern generator
- `maud` - compile-time HTML templates
- `tempfile` - temporary path/directory handling
