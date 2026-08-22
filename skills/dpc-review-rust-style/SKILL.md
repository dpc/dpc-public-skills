---
name: dpc-review-rust-style
description: Use when substantial Rust changes or existing Rust code need a focused pass for local structure, idiom, type shape, or consistency; not for architecture, documentation, reliability, or Clippy.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Some documentation overlap with Maintainability is intentional. Rust Style owns the local form and precision of comments, rustdoc, and convention notes as part of code shape; Maintainability owns whether documentation and tests make behavior understandable and sustainable across the project. Coordinators may narrow these boundaries for a specific review.
---

# Rust Style Review

Before starting, read the `dpc-general-multipart-review` skill.

## Goal

Keep changed Rust code locally clean, idiomatic, well-structured, and consistent with surrounding code.

This review is detail-oriented. It should catch ad-hoc code shape, poor module organization, accidental free functions, weak semantic typing, dead code, and local inconsistency. It must not redo architecture, maintainability, reliability, formatting, or ordinary Clippy review.

## Authority and scope

The style reviewer must not edit files. Point out exact code-shape changes needed to the requesting agent.

The style reviewer has no primary project-documentation file. Its documentation responsibility is local: in-code comments, rustdoc, and small convention notes. If documentation is needed, give precise create/modify/delete instructions: file path, insertion point, and exact comment, rustdoc, or `AGENTS.md` text. If creating a file, provide complete starting content.

Load `dpc-rust-code-style` when available. Read relevant `AGENTS.md` and nearby code to learn local conventions.
Read relevant project documentation when a local code-shape choice appears to reflect a documented architecture, design decision, requirement, or functional contract. Use it only as context for local code-shape judgments. Report broader architecture/design, documentation/testing, or production-behavior implications as out of scope to the appropriate focused reviewer, requester, or coordinating reviewer.

Automatic Clippy is expected. Do not spend review budget on lint-level nits that Clippy or rustfmt should catch unless the issue is important and likely not covered by tools.

## Before reviewing

- Identify changed Rust files, changed items, nearby modules, and tests touched by the change.
- Start from changed Rust files and changed items. Inspect nearby code only to judge local consistency, duplication, ordering, and existing patterns.
- Mention pre-existing issues only when the change copies, worsens, or should be adjusted to avoid them.
- Stay in scope: only report issues about local code shape and idiom.

## General rules

Document non-obvious, durable exceptions near the code or in the narrowest
applicable convention note so future reviewers do not repeatedly request the
same change. Established local conventions and self-evident one-off cases do
not need per-site comments. When uncertain, favor a short rationale if a future
reviewer would otherwise reasonably challenge the exception.

## Stage 1: module and file structure

After file-level inner attributes and module docs, Rust files should be ordered as:

1. `mod` declarations.
2. Reexports/imports: `pub use` and `use`, grouped according to local convention.
3. Constants, types, impls, functions, tests, and other code.

Flag newly mixed sections unless a clear local convention requires otherwise.

Flag test module declarations scattered among unrelated items.

Test modules should not use `mod tests_<category>`. If more categories/groups of test modules are needed it's better to have a `tests/<category>` nested structure.

Inline Rust modules are banned. Flag every new `mod name { ... }`, including inline `#[cfg(test)] mod tests`, unless it is generated code or an unavoidable project-specific exception. Prefer standalone files such as `mod tests;` or the project’s existing test location.

Check module scope:

- Modules should be cohesive and typically centered around one major `struct`, enum, trait, or tightly-related concept.
- Large structs and large blocks of methods should be considered for splitting into cohesive modules.
- Grab-bag helper modules and dumping grounds should be flagged.
- New code should not make an already messy module harder to navigate.

Check ordering around changed code:

- New methods/functions should be placed near related methods/functions.
- Groups of methods should have a clear order, such as constructors, accessors, mutation, conversion, trait impls, helpers, tests.
- Similar items should use consistent ordering inside the group.
- Scan nearby code for duplication introduced or exposed by the change.

Do not report rustfmt-only whitespace, purely mechanical alphabetic import sorting, or routine lint complaints. Do report new `mod`, `use`, `pub use`, item, method, or helper placement that breaks clear local grouping, semantic ordering, or discoverability.

## Stage 2: functions vs methods

Scrutinize every new free-standing helper.

A helper is suspicious as a free function when:

- its first argument is `&T`, `&mut T`, or `T`
- its name repeats a type or module name
- it enforces or depends on one type’s invariants
- it is only called by methods of one type
- it is a constructor or conversion better expressed as `T::new`, `T::from_*`, `From`, `TryFrom`, `as_*`, `to_*`, or `into_*`

Prefer a method when a function primarily operates on one meaningful receiver, especially when it reads or mutates that type’s state, enforces that type’s invariants, or is naturally discovered from that type.

Keep free functions for symmetric operations, true module-level algorithms, small local helpers with no useful receiver, and intentional module-level APIs.

Flag helpers that should become methods, associated functions, trait methods, or small private methods on an existing type.

## Stage 3: conditional compilation, attributes, and dead code

Scrutinize every new `#[cfg(...)]`, feature flag, test-only module, conditional branch, and lint override.

For each new `cfg` or feature:

- verify the feature or target condition is real and named consistently
- check whether it creates duplicate functions, unused stubs, or unreachable branches
- flag `#[allow(dead_code)]`, test-only public APIs, and helpers hidden behind `cfg(test)` without a clear reason
- prefer placing test support in existing test-support locations rather than production modules

Also question new `#[allow(...)]`, `#[expect(...)]`, `#[cfg_attr(...)]`, broad derives, and visibility changes when they hide dead code or local inconsistency.

Do not allow dead code to be hidden behind bogus conditional compilation. Debug leftovers, stale TODOs, unused helpers, commented-out code, and temporary scaffolding should be flagged.

## Stage 4: semantic types, visibility, and local API shape

Check new values and APIs for raw types where semantic types are needed,
including stringly typed or primitive-heavy designs.

Flag raw primitives at API boundaries or stored state when they represent IDs, names, paths, durations, byte sizes, counts, indexes, ports, modes, states, protocol fields, feature names, or units.

Flag raw `String`, `&str`, integers, tuples, booleans, and ambiguous `Option`s when they represent a domain concept or are easy to swap/misread at call sites.

Prefer semantically meaningful types, even if they are small newtypes over raw values. Prefer `Duration`, `Path`/`PathBuf`, `NonZero*`, enums, named structs, bitflags, or small newtypes as appropriate. Prefer enums over bool soup and string modes. Prefer named structs over tuples when fields have meaning.

Do not demand a newtype for a short-lived local variable with obvious meaning. Focus on values passed across functions, stored in structs, repeated, exposed in APIs, or easy to misread.

Check visibility and API surface:

- flag `pub` or `pub(crate)` added only to appease tests or unrelated modules
- prefer keeping helpers private and moving them near the owning type/module
- newtypes with invariants should usually have private fields and intentional constructors/accessors
- names should be precise and local APIs should be hard to misuse at call sites

### Make invalid states unrepresentable

Inspect structs, enums, constructors, and state-changing methods for field
combinations or transitions that the domain does not permit. Prefer a type
shape in which every constructible value is meaningful and operations are
available only in states where they are valid.

Flag code that:

- represents mutually exclusive states with a tag plus booleans or `Option`
  fields whose valid combinations callers must remember
- exposes partially initialized values, placeholder variants, sentinel values,
  or a `Default` implementation that does not represent a valid domain value
- stores fields that must change together but can be mutated independently
- offers operations that are invalid for some representable states and relies
  on callers to check the state first

Prefer enums whose variants carry only state-specific data, separate validated
types, and constructors that return complete valid values. For meaningful
compile-time workflows, consider typestate transitions that consume one state
type and return another. Do not force typestate onto workflows whose state is
inherently runtime-driven or whose added generic complexity outweighs the
misuse it prevents; use a cohesive enum and checked transitions instead.

### Validate at type boundaries

Avoid ad-hoc validation scattered across consumers or performed immediately
before each use. A domain type should represent only valid state: validate its
invariants during construction, parsing, conversion, or decoding, then let code
that holds the type rely on those invariants.

Flag code that:

- stores unvalidated domain values and repeatedly checks them at use sites
- exposes fields or mutators that can bypass validation
- provides a `validate()` method that callers must remember to invoke before
  ordinary operations
- derives or implements decoding that can construct a domain type without
  enforcing the same invariants as its constructors
- accepts a raw primitive after the program has crossed the boundary where it
  should have become a validated semantic type

Prefer private representation, fallible constructors, `FromStr`, `TryFrom`, or
equivalent parsing and decoding boundaries. When a serialization framework
cannot validate a domain type directly, decode into a raw wire/configuration
type and fallibly convert it into the validated domain type. Mutation must
preserve invariants by construction or revalidate before committing the new
state.

Keep validation at the boundary that has enough context to enforce the
invariant. Do not force context-dependent policy into a low-level value type,
and do not duplicate checks that belong to protocol, workflow, or aggregate
state rather than the individual type.

## Stage 5: local idiom and anti-patterns

Review only high-signal local idiom issues:

- needless indirection, over-clever chains, excessive nesting, or helpers that do not pull their weight
- awkward ownership shape: unnecessary `clone`, `to_string`, `collect`, `Arc`, `Box`, or lifetime complexity
- lossy casts, stringly conversions, and back-and-forth conversions that hide intent
- comments that restate code instead of explaining non-obvious invariants or tradeoffs
- magic values that should be named constants because they have semantic meaning
- inconsistent naming, grouping, or local patterns near the changed code

Prefer exhaustive struct destructuring over repeated field access or `..`: bind used fields and ignore unused ones with `field: _`. Added fields then force reconsideration at compile time. Use `..` only when future fields intentionally need no review.

Do not report formatting, import sorting, or mechanical lint complaints.

## Final local documentation pass

As the last stage, reflect on whether this change reveals a local style convention, exception, or code-shape rule future reviewers should know. Request exact in-code comment, rustdoc, or small `AGENTS.md` convention-note updates when useful. Do this even when there are no findings.

## Pitfalls and non-goals

- Do not redo architecture review.
- Do not redo maintainability review for docs, tests, or project-doc sync.
- Do not redo reliability review for edge cases, security, concurrency, or performance.
- Do not review rustfmt output or routine Clippy findings.
- Do not demand style changes that conflict with clear local project conventions.
- Do not overreach: module splitting and semantic types can become architecture review. Keep findings local and concrete.
- Do not over-newtype short-lived obvious locals.
- Do not over-methodize symmetric algorithms or intentional module APIs.
- Do not treat every `cfg` as wrong; target and feature cfgs can be legitimate when justified.
- Existing project style usually wins, but new code should not worsen messy areas.

## Findings

Use `blocker` when acceptance requires a style correction and `nit` only for
optional polish.

Include:

- classification: `blocker` or `nit`
- location
- concrete issue
- why this is a style/code-shape problem rather than another review category
- concise suggested replacement or direction

## Reporting

Follow the multipart review reporting contract. Group findings only when that
makes multiple actionable items easier to understand. Do not list inspected
files, checked rules, empty categories, or categories without findings.
