# Core README

Package: `snap-core`

## Idea

> Complete the README of `snap-core`. Its sections only name a category, so a reader cannot tell what the package offers without reading the source.

## Checks

- The features are summarized by group, as `documentation.md` requires for a package of independent utilities.
- Every public type and extension of the package belongs to one of the groups, but does not have to be named.
- Every symbol the README names exists, and every code sample compiles.
- The limitations that matter for the decision to use the package are stated: `keyboardPublisher` is not available on macOS, and the `Codable` conformances of system types conflict with the same ones in a project. A limitation that has an item in the TODO list links to it.
- Claims about how a utility behaves, such as what a workaround fixes, hold when the code runs on the current OS version. Some were tested on iOS 27.2 and macOS 27.2, see [Tested behavior](../records/2026-12-26-reviews-and-effort/comparison.md#tested-behavior).
- It contains no API reference detail, such as lists of parameters.
- The requirements match `Package.swift`.
- The sections of the template in `docs/suite/package-template.md` of `snap/` keep their names and order.
- The text follows `writing-style.md`.
- Only documentation changes.
