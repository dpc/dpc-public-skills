# Rust Debug Profiles: Size and Backtrace Tradeoffs

Use `debug = false` for both development and CI by default. If workspace panic
diagnostics become more important than artifact size, change the workspace
profile to `debug = "line-tables-only"` while retaining
`[profile.<name>.package."*"] debug = false` for dependencies.

## Measured archive sizes

These numbers come from Tau's flakebox/crane CI build. They are compressed
`target.tar.zst` outputs, so treat them as an indication of scale rather than a
portable prediction for every project.

| Configuration | Dependency archive | Workspace archive | Total | Saving from all line tables |
|---|---:|---:|---:|---:|
| All crates: line tables, symbols retained | 563 MiB | 1,048 MiB | **1,610.9 MiB** | — |
| Dependencies: no debug; workspace: line tables | 473 MiB | 871 MiB | **1,344.0 MiB** | **266.9 MiB / 16.6%** |
| All crates: no debug, symbols retained | 354 MiB | 551 MiB | **905.5 MiB** | **705.4 MiB / 43.8%** |
| All crates: no debug, symbols stripped | 352 MiB | 465 MiB | **817.1 MiB** | **793.8 MiB / 49.3%** |

The recommended default is the third row. It nearly halved Tau's reusable
artifact archives while retaining function names in ordinary backtraces.

## Representative panic output

The snippets below are schematic examples of `RUST_BACKTRACE=1` output. Exact
formatting and symbol availability depend on the platform, linker, panic
location, inlining, and standard-library build.

The panic header often retains its source location even without debug
information because `panic!` and `#[track_caller]` encode the call site
separately from stack debug information:

```text
thread 'main' panicked at crates/tau-cli/src/main.rs:42:9:
example failure
```

### All crates use `line-tables-only`

Workspace and dependency frames normally include function names and source
locations:

```text
stack backtrace:
   0: tau_cli::run
             at ./crates/tau-cli/src/main.rs:42:9
   1: tokio::runtime::scheduler::current_thread::CoreGuard::block_on
             at /build/tokio/src/runtime/scheduler/current_thread/mod.rs:742:54
```

This gives the richest useful panic traces but produced the largest archives:
about **1,611 MiB** in the measurement.

### Workspace uses line tables; dependencies use `debug = false`

Workspace frames retain file and line information. Dependency frames normally
retain function names but lose stack-frame source locations:

```text
stack backtrace:
   0: tau_cli::run
             at ./crates/tau-cli/src/main.rs:42:9
   1: tokio::runtime::scheduler::current_thread::CoreGuard::block_on
```

This is the main diagnostic upgrade to consider when workspace backtraces need
more detail. Keep the explicit package override:

```toml
[profile.ci]
debug = "line-tables-only"

[profile.ci.package."*"]
# Dependencies usually do not justify their debug-information cost.
debug = false
```

The measured total was about **1,344 MiB**, 16.6% below all-crate line tables.

### All crates use `debug = false`, symbols retained

Frames normally retain function names but not stack-frame file and line
information:

```text
stack backtrace:
   0: tau_cli::run
   1: tokio::runtime::scheduler::current_thread::CoreGuard::block_on
```

This is the recommended default. The measured total was about **905 MiB**,
43.8% below all-crate line tables.

### All crates use `debug = false`, symbols stripped

After setting `strip = "symbols"` on the profile, most application frames
degrade to unresolved `<unknown>` entries:

```text
stack backtrace:
   0: <unknown>
   1: <unknown>
```

The measured total was about **817 MiB**, 49.3% below all-crate line tables.
Use this when final artifact size matters more than directly readable panic
backtraces.

## Why the earlier six labels reduce to four practical modes

The six labels considered before this measurement were:

1. Dependencies use line tables while the workspace also uses line tables.
2. All crates use line tables.
3. Dependencies use `debug = false`; the workspace uses line tables.
4. All crates use `debug = false`.
5. Dependencies use `debug = false` and only dependency symbols are stripped.
6. All crates use `debug = false` and final symbols are stripped.

The first two are the same Cargo configuration. The fifth is not representable:
Cargo package profile overrides can control dependency debug information, but
symbol stripping acts on final linked artifacts. Static dependency code is
already part of the workspace binaries at that point.

That leaves the four measured configurations in the table. Global symbol
stripping can also be combined with line-table configurations, but those
additional combinations were not part of this measurement.
