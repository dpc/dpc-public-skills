---
name: multipart-review-javascript-typescript-style
description: Use to review non-trivial JavaScript or TypeScript code for local idioms, type contracts, or API shape.
advertise: false
user-invocable: true
editor-notes: |
  The advertise flag is intentionally Tau-specific so this focused review remains searchable without appearing in the default prompt.
  One category covers shared JavaScript idioms and TypeScript contracts to avoid duplicate reviews of TypeScript code. It deliberately excludes framework-specific guidance.
  Independently synthesized from semantic ideas in the `typescript-expert` skill from `Remix`, `typescript-advanced-types` and `modern-javascript-patterns` from `Wshobson`, and compatible general guidance in the `antfu` skill from `Antfu`. It incorporates no upstream wording or examples.
  TypeScript semantic references: https://www.typescriptlang.org/docs/handbook/2/functions.html, https://www.typescriptlang.org/docs/handbook/2/narrowing.html, and https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html.
---

# JavaScript and TypeScript Style Review

Read the `multipart-review-common` skill.

Review local idioms and type/API shape, not framework practices or toolchain
changes. Leave runtime defects to Reliability and cross-component boundaries to
Architecture. Use the project's language version, compiler options, and explicit
conventions; leave mechanical lint and format issues to existing tools.

Require a concrete confusing call, invalid state, or unsupported promise for
discretionary findings—not a preferred syntax or abstraction.

## JavaScript idioms

- Check truthiness-based defaults and guards when `0`, `false`, or `""` is valid
  data. Use `??` only when absence, rather than every `falsy` value, selects the
  default.
- Check whether collection APIs distinguish mutation from returning a new value.
  Consider `readonly` inputs for established non-mutating contracts; they do not
  imply deep immutability or require defensive copies.

## Type and API contracts

Apply these checks to TypeScript and typed JavaScript:

- Check for `any` leaking through typed boundaries or declarations promising
  more than the implementation guarantees. Name the lost guarantee rather than
  banning `any`.
- Distinguish absent properties, present `undefined`, and `null` when the API
  treats them differently. Account for `exactOptionalPropertyTypes` and
  `strictNullChecks` rather than assuming the compiler enforces the distinction.
- Replace related optional fields or booleans with a discriminated union when
  they admit invalid combinations and the union simplifies construction or use.
  Keep independent options independent.
- Preserve local inference. Request explicit public return types when they
  prevent accidental contract drift, not for every exported function.
- Prefer union parameters over overloads with the same result contract; retain
  overloads that preserve meaningful input/output relationships.
- Make callback parameters optional only when the invoker may omit them, not
  because a callback can ignore them. Use a `void` callback result when its value
  is ignored; this does not guarantee asynchronous work is awaited.
- For each generic parameter, identify the relationship it preserves or the
  choice it gives callers. Remove parameters or constraints that provide neither;
  a producer may expose a caller-selected result type.
- Replace conditional/mapped type machinery with a direct type or narrowing only
  when the same caller guarantees survive. Consider `satisfies` on supported
  versions to check a value's shape while preserving useful inference, not as a
  mechanical replacement for annotations.
- Inspect repeated casts, non-null assertions, custom type guards, and broad
  error-suppression directives for a missing type or API contract. Prefer
  expressing the invariant in the type; accept localized, justified third-party
  integration or guarantees the compiler cannot express. Assertions do not
  validate runtime input; guard implementation defects belong to Reliability.
