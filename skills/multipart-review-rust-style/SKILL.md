---
name: multipart-review-rust-style
description: Use to review non-trivial Rust code with a focused pass for local structure, idiom, ownership shape, semantic types, or consistency.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  Some documentation overlap with Maintainability is intentional. Rust Style owns the local form and precision of comments, rustdoc, and convention notes as part of code shape; Maintainability owns whether documentation and tests make behavior understandable and sustainable across the project. The triage reviewer may narrow these boundaries for a specific review.
---

# Rust Style Review

Read the `multipart-review-common` skill.

## Goal

Keep changed Rust code locally clean, idiomatic, well-structured, and consistent with surrounding code.

This review is detail-oriented. It should catch ad-hoc code shape, poor module organization, accidental free functions, weak semantic typing, dead code, and local inconsistency. It must not redo architecture, maintainability, reliability, formatting, or ordinary Clippy review.

## Authority and scope

Rust Style owns local type and API shape that makes enforcing established
invariants intrinsic rather than dependent on caller discipline. Architecture
owns where those invariants belong across components. Reliability owns the
correctness of actual runtime checks and transition implementations.
Keep module splitting and API reshaping local; forward broader discoveries
through the shared contract rather than investigating them twice.

Documentation responsibility is local: comments, rustdoc, and small convention
notes. Identify where documentation belongs and what it must explain. Supply
exact wording only when wording itself matters.

Read relevant `AGENTS.md` and nearby code to learn local conventions.
Read relevant project documentation when a local code-shape choice appears to reflect a documented architecture, design decision, requirement, or functional contract. Use it as context for local code-shape judgments.

Automatic Clippy is expected. Do not spend review budget on lint-level nits that Clippy or rustfmt should catch unless the issue is important and likely not covered by tools.

## Before reviewing

- Identify changed Rust files and changed items, or the explicitly selected code area for an existing-code review, plus nearby modules and relevant tests.
- Start from those changed files and items or the explicitly selected code area. Inspect nearby code only to judge local consistency, duplication, ordering, and existing patterns.
- Do not expand the investigation beyond that scope to audit pre-existing problems. Forward material incidental discoveries through the shared contract's category-routing and follow-up rules. Keep acceptance-required Rust Style corrections as findings; route other-category discoveries as short leads regardless of their apparent severity.

## General rules

Follow explicit project instructions and documented exceptions. Nearby code
informs discretionary choices; its existence alone does not override an explicit
rule. Ask the triage reviewer—or the requester when reviewing directly—to
resolve conflicting explicit instructions.

For discretionary reshaping, identify a concrete improvement in readability,
discoverability, invariant enforcement, or misuse prevention. Account for added
wrappers, conversions, indirection, and lifetime complexity. Do not recommend a
more elaborate representation merely because it is more abstract or more
strongly typed. This does not relax explicit project conventions.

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

Report new `mod`, `use`, `pub use`, item, method, or helper placement that breaks clear local grouping, semantic ordering, or discoverability.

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
- put trait bounds on the narrowest method or impl that needs them; retain type-level bounds required by the representation or `Drop`

### Make invalid states unrepresentable

Inspect structs, enums, and constructor and method signatures for field
combinations or operations that the domain does not permit. Prefer a type
shape in which every constructible value is meaningful and operations are
available only in states where they are valid.

Flag code that:

- hides an implicit state machine in flags or `Option` fields whose valid
  combinations callers must remember, with or without a separate state tag
- exposes partially initialized values, placeholder variants, sentinel values,
  or a `Default` implementation that does not represent a valid domain value
- stores fields that must change together but can be mutated independently
- offers operations that are invalid for some representable states and relies
  on callers to check the state first

Prefer an explicit enum variant for each mutually exclusive state, carrying
only the data valid in that state: `Idle`, `Running(Job)`, `Failed(Error)`.
Use separate validated types and constructors that return complete valid values.

For meaningful compile-time workflows, consider typestate transitions that consume one state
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
- provides a decoding route that bypasses the validated construction boundary
- accepts a raw primitive after the program has crossed the boundary where it
  should have become a validated semantic type

Prefer private representation, fallible constructors, `FromStr`, `TryFrom`, or
equivalent parsing and decoding boundaries. When a serialization framework
cannot validate a domain type directly, decode into a raw wire/configuration
type and fallibly convert it into the validated domain type. Prefer mutation APIs
that preserve invariants by construction or require validation before committing
new state. Review these boundary and API choices here; route suspected defects
inside validation, decoding, and transition implementations to Reliability.

Keep validation at the boundary that has enough context to enforce the
invariant. Do not force context-dependent policy into a low-level value type,
and do not duplicate checks that belong to protocol, workflow, or aggregate
state rather than the individual type.

### Return values

- Prefer returning computed values over output parameters. Keep mutable parameters for intentional state mutation, buffer reuse, streaming, or FFI.
- Return useful information already computed when nearby callers otherwise repeat a lookup, parse, or traversal. Do not enlarge results for hypothetical future needs.

### Conversion and reference traits

- Use `Deref`/`DerefMut` only for intentionally transparent, pointer-like wrappers—not to avoid forwarding methods or simulate inheritance. Prefer explicit accessors or `AsRef` for views.
- Reserve `From` for infallible, semantically lossless, value-preserving, unambiguous conversions. Use `TryFrom` for fallibility and named methods for policy choices or deliberate loss.
- Check conversion names against behavior: `as_*` exposes a cheap borrowed view, `to_*` may do conversion work, and `into_*` consumes the source. `to_*` need not return owned data; `into_*` need not be cheap.
- Use `AsRef` for reference access; use `Borrow` only when owned and borrowed forms agree on equality, ordering, and hashing. Route defects in those implementations to Reliability.

Review these semantic choices, not signature-level conventions already checked by Clippy.

## Stage 5: local idiom and anti-patterns

Review only high-signal local idiom issues:

- needless indirection, over-clever chains, excessive nesting, or helpers that do not pull their weight
- lossy casts, stringly conversions, and back-and-forth conversions that hide intent
- magic values that should be named constants because they have semantic meaning
- inconsistent naming, grouping, or local patterns near the changed code

Check whether parameters, return values, and stored fields express the intended
ownership. Before flagging allocation, cloning, collection, or shared ownership,
identify a simpler ownership arrangement and account for the coupling or
complexity it introduces. Do not trade clear ownership for elaborate borrowing
merely to remove a copy.

Prefer exhaustive struct destructuring over repeated field access or `..`: bind used fields and ignore unused ones with `field: _`. Added fields then force reconsideration at compile time. Use `..` only when future fields intentionally need no review.

## Final local documentation pass

Ask what each comment adds that clearer code could not express.

- Recommend deleting obvious restatements. If a comment explains what an identifier
  denotes, suggest a better name. Keep that explanation only if a precise
  name would be impractically long.
- Prefer types and control flow that enforce invariants over comments asking
  readers to remember them. Keep non-obvious rationale, tradeoffs, and safety
  arguments close to the code.
- Replace long technical explanations with a link to the relevant spec record
  or equivalent project documentation. Retain the local constraint and why it
  matters here.
- Apply the same scrutiny to rustdoc. Trim prose that repeats names, types,
  or guarantees Rust already enforces. Keep useful public API examples and
  contracts callers cannot infer from the signature, such as when a function
  panics or what callers must guarantee for safety.

Consider whether the change reveals a durable local convention
or exception future reviewers should know, even when there are no other findings.
Request a note only when it will guide future work, not to memorialize every
review suggestion. No documentation change is needed when existing guidance and
code already explain the decision.

## Reporting

Follow the multipart review reporting contract. For each finding, explain the
local code-shape benefit or explicit convention that warrants the suggested
replacement. Make category ownership clear when the issue could otherwise be
mistaken for an architecture, maintainability, or reliability finding.
