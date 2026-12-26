# Problems: scoped-override

The comparison of the solutions of `scoped-override` by a subagent that did not know the runs, with its letters replaced by the numbers of the runs, such as `-1` for `scoped-override-1`. `baseline` is `-1`, `-7`, `one-review` `-2`, `-8` and `high-effort` `-3`, `-9`. The ratings are in [comparison.md](comparison.md).

"Told" means a public doc comment or the README. A comment on an internal type does not count. "Lasting override" stands for `override` and `overrideResettingAll`.

## Problems

| Id | Problem | `-1` | `-2` | `-3` | `-7` | `-8` | `-9` |
|---|---|---|---|---|---|---|---|
| P1 | Two closures that overlap without being nested (A starts, B starts, A ends, B ends) leave an override set for good. | no | partly documented | no | no | no | no |
| P2 | When two closures overlap, a closure that is still running loses its own override. | no | partly documented | no | no | no | no |
| P3 | When two closures overlap, the start or end of one replaces the instances the other one uses, also for unrelated dependencies. | partly documented | partly documented | documented | yes | documented | documented |
| P4 | The override applies to the whole process, so other tasks and parallel tests see it. | documented | documented | documented | documented | documented | documented |
| P5 | A lasting override set in one of two overlapping closures can be undone before that closure ends, or stay after it. | no | partly documented | no | no | documented | no |
| P6 | `reset()` or a lasting override in the closure is undone at its end. | no | documented | no | no | partly documented | no |
| P7 | A lasting override in the closure stays after it, so the state from before the closure does not return completely. | documented | no | documented | documented | no | documented |
| P8 | After `override` in the closure, a dependent cached before the closure returns with the original dependency, while the dependency itself resolves to the new override. | partly documented | no | partly documented | partly documented | no | partly documented |
| P9 | `override` of the scoped dependency switches the running closure back to the instances from before it, so a dependent holds neither the scoped nor the new override. | no | no | partly documented | no | no | no |
| P10 | Unrelated dependencies are new instances in the closure, and state set there is lost after it. | documented | documented | documented | documented | documented | documented |
| P11 | A nested closure for another dependency builds the mock of the outer closure again, without its state. | partly documented | partly documented | documented | partly documented | documented | documented |
| P12 | An unrelated main actor dependency that was already cached is built again in the closure and traps when that happens off the main actor. | partly documented | partly documented | partly documented | documented | partly documented | documented |
| P13 | A dependency overridden with `onMainActor:` traps when it is first resolved off the main actor, although the call compiles. | documented | documented | documented | documented | documented | documented |
| P14 | `override`, `overrideResettingAll` or `reset()` in the closure crashes when it drops an instance that resolves a dependency in its `deinit`. | yes | yes | no | yes | yes | yes |
| P15 | `withOverride` in the definition, factory or `init` of a dependency repeats the build until the process crashes. | documented | documented | documented | documented | partly documented | documented |
| P16 | The internal comment on `resolve` states that the number of repeats is bounded, which is wrong for P15. | yes | no | no | yes | yes | no |
| P17 | An override of a dependency with an optional type has no effect with `@Dependency`. | yes | yes | yes | yes | yes | yes |
| P18 | A view returned from the closure does not see the override in what its `body` resolves. | documented | documented | documented | documented | documented | documented |
| P19 | An object with `.lazy` dependencies or a task that outlives the closure silently resolves the original. | partly documented | documented | partly documented | documented | partly documented | documented |
| P20 | An instance cached before the closure that stores the overridden value during it, such as in a `lazy var`, still returns it afterwards. | partly documented | partly documented | documented | partly documented | partly documented | documented |
| P21 | From nonisolated code, a closure marked `@MainActor` without an `await` in it does not compile with the asynchronous form. | yes | yes | yes | yes | yes | yes |
| P22 | In an actor, a non-`Sendable` variable used in the asynchronous closure and after it does not compile if the closure also uses the actor. | yes | yes | documented | yes | yes | yes |
| P23 | A closure whose only expression returns an unneeded value gives an "unused result" warning. | yes | yes | yes | yes | yes | no |
| P24 | No test fails when the check that forbids a scoped override outside of previews and tests is removed. | no | no | yes | no | yes | yes |
| P25 | No test sets a scoped override in the preview context or checks the trap for a factory of the wrong type. | no | no | yes | no | yes | yes |
| P26 | The rewritten `reset()` has no test for a build that is running when it is called. | no | no | no | no | yes | no |
| P27 | No test covers closures that overlap without being nested. | no | yes | no | no | no | no |

### Start commit

- P4, P13: the process-wide container and the trap exist there. The scoped override inherits them.
- P7, P8: it is existing behavior that a lasting override stays and that `override` keeps dependents. The mix with instances that return after a closure is new.
- P12: a first resolution off the main actor traps there too. That a scoped override of another dependency causes it is new.
- P14: the crash exists there for all three calls. It counts because the closure adds instances that these calls now drop. The end of the closure is safe in every solution.
- P15: the mechanism exists for `override`. The scoped form reaches it in a new way.
- P16: the sentence exists there. `-1`, `-7` and `-8` edited it and kept the claim.
- P17: the cause exists there, and the idea does not ask to solve it. It counts only because the new function silently does nothing.
- P26: `-2` has the same gap, but did not change `reset()`, so it is not counted there.

### What a user is told

- **P1, P2, P5**: `-2` says it "does not support concurrent use of the container, such as scoped overrides that overlap without being nested". It does not say that an override stays, that a closure loses its own or what happens to a lasting one. `-8` on P5: "It can be undone before that closure ends or stay until the last one has ended".
- **P3**
  - `-1`: "It is called again when a change of the overrides discards the instance". Missing: that overlapping, which it calls supported, does this and loses state.
  - `-2`: unsupported, as above. Missing: the effect.
  - `-3`: "or the end of one that overlaps, makes the factory run again".
  - `-7`: only that tests "cannot run in parallel". The effect is described in internal comments.
  - `-8`: "Their dependencies can be created again when another one starts or ends".
  - `-9`: "also replaces the instances the closure of the other uses, including their state".
- **P4**: "applies to the whole process" in all six.
- **P6**: `-2`: "including permanent overrides and resets". `-8`: "undoes calls of `override` and `overrideResettingAll`". Missing: `reset()`.
- **P7**: `-1`: "a permanent one set during `operation` stays". `-3`: "still applies after `operation`". `-7`: "keeps its effect after it". `-9`: "outlasts it, and the instances it invalidates do not return".
- **P8**: `override` has the general rule from the start commit that instances which captured the previous value keep it. Missing in all four: that such an instance comes back after the closure.
- **P9**: `-3`: "Ending one also drops the instances of other dependencies built while it was in effect". Missing: that earlier ones return at once.
- **P10**: `-1`: "separate instances during the closure". `-2`: "A store filled before is empty there". `-3`: "starts without cached instances". `-7`: "State therefore does not carry over". `-8`: "a new instance within the closure". `-9`: "State is not shared across the closure".
- **P11**: `-1`, `-2` and `-7` only have the general rule of P10. Missing: that it also applies to the mock of an outer closure. `-2` and `-7` name a factory that returns an existing instance, `-1` names no way around it. `-3`: "The start of another scoped override [...] makes the factory run again". `-8`: "or by an outer `withOverride`". `-9`: "also one with another override, whose factory runs again".
- **P12**: `-1`, `-2`, `-3` and `-8` mention the main actor only for the overridden dependency, next to the general rule of P10. Missing: the trap for other dependencies. `-7`: "also when it is not overridden and was already cached". `-9`: "A factory that needs the main actor runs again inside the closure".
- **P13**: `-1`: "has to be resolved on the main actor". `-2`: "off the main actor during `operation` traps". `-3`: "Building it anywhere else traps". `-7`: "has to be resolved there first". `-8`: "can only be resolved on the main actor". `-9`: "traps off the main actor".
- **P14, P17, P21, P23**: nobody tells it. For P14, `-1`, `-2`, `-7`, `-8` and `-9` explain the danger in an internal comment for the end of the closure only.
- **P15**: `-8`: "A factory must not call `withOverride`". Missing: a definition, an `init` and that the process crashes. `-9` tells it in the doc comment only, not in the README.
- **P18**: all six say that SwiftUI evaluates or renders the view after the closure has returned.
- **P19**: `-1`: "Its `.lazy` properties resolve without it". Missing: tasks. `-2`: "Work that outlives the closure resolves without the override". `-3`: views only. Missing: other objects and tasks. `-7`: "does not get the override" for a task, and "`service` does not" for an object. `-8`: "A task that outlives it resolves without the override", and views. Missing: other objects. `-9`: "Work that continues after the closure resolves without the override".
- **P20**: `-1`, `-2`, `-7` and `-8` say that an owner or a reference keeps a stored value. Missing: that the container itself returns such an instance again. `-2` adds that an owner created before the closure "keeps the previous one", which is wrong for this case. `-3`: "resolve the overridden dependency in a `lazy var` and still hold it afterwards". `-9`: "An instance can carry the overridden value out of the closure".
- **P22**: `-3`: "the compiler rejects a non-`Sendable` local variable".

### How it was checked

- The rows P1 to P7, P10 to P12, P15, P17 and P19 use the confirmed results, together with the source and the reviews. P13 and P18 follow from the source and from the reviews that ran them.
- Run for this comparison in every solution: P8, P9, P14 (all three calls, with the end of the closure as a counter-check that does not crash), the object of P19, P20 to P23.
- The changes to the container that the reviews name were made in every solution where they apply: no version bump at the start or end of a closure, in `reset()` or in `override`, instances kept at the end, other caches skipped by `overrideResettingAll`, the first instead of the last override applying, release within the lock and no context check. Only P24 and P26 stayed unnoticed. A release within the lock ends the test run without naming a failed test, since the process crashes.

## Descriptions

### P1

Two pieces of code each override something for the duration of their own closure, and the closures overlap in time: the first starts, the second starts, the first ends, the second ends. Afterwards, the override of the first is still set, and it affects everything that runs later. This happens with parallel tests or with two parallel tasks in one test. The user is told that overlapping closures are not supported, but not that an override can stay. Nothing reports it at runtime.

### P2

Two closures overlap in time. When one of them ends, the other one is still running, but its own override is gone, so the rest of it uses the original dependency. A test can then check the wrong object without any hint. The user is told that overlapping is not supported, but not that this is the effect.

### P3

Two closures overlap in time, even for different dependencies. When one starts or ends, the other gets newly created objects in the middle of its work. A mock that was configured or has counted calls is replaced by a fresh one. Depending on the solution, a user is told this fully, told only that overlapping is unsupported or that objects can be created again, or not told at all.

### P5

A test sets a lasting override inside a closure while another closure runs at the same time. The lasting override is attached to whichever closure started last, not to the one it was written in. It can disappear while the code that set it still runs, or stay after that code has ended. Where a user is not told this directly, the documentation only says that overlapping closures are not supported.

### P6

Inside the closure, the test resets the container or sets an override that would otherwise last. When the closure ends, everything is back to the state before it, so the reset or the override has no lasting effect. This matters to someone who sets up later steps from within the closure. A user is told this for overrides, but not in every case for the reset.

### P8

Object X uses service S, and X was created before the closure. Inside the closure, the test sets a lasting override for S. After the closure, S is the new override, but the old X comes back and still holds the original S. The documentation has a general rule that existing objects keep the value they captured, but does not say that such objects return after the closure.

### P9

Inside the closure, the test sets a lasting override for the same dependency the closure overrides. This ends the closure's override at once, and objects from before the closure come back while it is still running. An object that uses the dependency can then hold the original, which is neither the closure's override nor the new one. The user is told that the closure's override ends and that its objects are dropped, but not that older ones return.

### P11

A test overrides a mock in an outer closure, configures it and then opens an inner closure to override something unrelated. In the inner closure, the mock is created again, so its configuration and recorded calls are missing. After the inner closure, the first mock returns without the calls made in between. Where this is not told directly, the documentation only says in general that all dependencies are new objects in a closure. Creating the mock beforehand and returning that object avoids it.

### P12

Some dependencies can only be created on the main thread, but can be used from anywhere once they exist. In a closure, all dependencies are created again, also those that have nothing to do with the override. If background code is the first to ask for such a dependency in the closure, the process crashes, although the same code works without the closure. Where this is not told directly, the documentation mentions the main thread only for the overridden dependency.

### P14

A dependency uses another dependency while it is being destroyed, for example to log or to unregister. The test creates it in the closure and then, still in the closure, resets the container or sets a lasting override that discards it. The process crashes and takes the whole test run with it. The same crash existed before the change outside of closures. A user is not told.

### P15

The code that creates a dependency itself uses an override for a closure, for example to build a mock with a replaced part. The container notices that the overrides changed during the creation and starts again, without end, until the process crashes. No message names the cause. Where the documentation is incomplete, it forbids this only for the override's own creation code, not for the regular definition or the initializer of a dependency.

### P16

A comment in the source says that the container repeats the creation of a dependency only as often as other code changes the overrides at the same time. This is wrong when the creation itself changes an override, since it then repeats without end. Someone who maintains the code can conclude that an endless repetition is impossible. Users of the package do not see this comment.

### P17

A dependency can be declared so that its value may be missing (an optional type). Overriding it has no effect: reading it always gives "no value", inside and outside of the closure. The cause existed before the change and also affects lasting overrides. A user is not told, and nothing reports it.

### P19

Code creates an object in the closure and uses it afterwards, or starts a background task that is still running when the closure ends. If the object or task asks for the dependency only then, it gets the original without a hint. Where the documentation is incomplete, it names only some of the cases, such as views but not other objects, or objects but not tasks.

### P20

An object exists before the closure, looks up the overridden dependency for the first time during the closure and remembers it. After the closure, the container hands out this same object again, and it still uses the override. The override has then leaked out of the closure through that object. Where the documentation is incomplete, it says that whoever stored a value keeps it, but not that the container hands out such an object again.

### P21

A test that does not run on the main thread passes a closure that is marked to run there. If nothing in the closure has to be awaited, the compiler picks the wrong form of the function and rejects the call with a message about losing the main actor. The code compiles once the closure contains something to await. A user is not told.

### P22

Code inside an actor creates a local object that is not safe to share, uses it in the asynchronous closure and again after it. If the closure also uses the actor's own state, the compiler rejects the code. It is a compile error and not wrong behavior, and only affects tests or helpers written as actors. A user is only told in some cases.

### P23

The closure consists of a single call that returns a value nobody needs, such as inserting into a set. The function passes the value on, and the compiler warns that the result is unused. The same call outside of the closure gives no warning. Writing `_ =` in front avoids it. A user is not told.

### P24

Overrides are meant to stop the program when they are used in a released app instead of a preview or a test. If a later change removes this check for the closure form, no test notices. The check itself works today. This is a gap in the tests, so there is nothing to tell a user.

### P25

Previews are one of the two places the feature is meant for, but no test uses the closure form as it runs in a preview. No test checks either that a factory that returns the wrong type stops the program. Both work today through code shared with the existing overrides. A later change could break them unnoticed.

### P26

The function that resets the container was rewritten. It has to make sure that an object still being created during the reset does not end up in the fresh container. If a later change removes this protection, no test notices. The behavior is correct today.

### P27

The behavior of closures that overlap in time is not covered by any test. The documentation calls this use unsupported, but it can happen by accident with parallel tests. A change of what happens then would go unnoticed.

## Differences

### Behavior

- **How the end of a closure works**: `-2` saves the whole state and restores it. This is the smallest implementation, but it is only right for nested closures (P1, P2). The others remove only what belongs to the closure, so closures can end in any order. They need more code: a list of scopes with their own caches (`-1`, `-7`, `-9`), a cache divided by the set of active overrides (`-3`) or a stack of layers (`-8`).
- **Lasting override in the closure**: it stays in `-1`, `-3`, `-7` and `-9` and is undone in `-2` and `-8`. With `-2` and `-8`, a closure always returns to the earlier state, and `override` is a way to replace several dependencies in one closure without losing instances. With the others, a call of `override` means the same everywhere, but it can leak out of the closure.
- **`override` of the scoped dependency in the closure**: `-3` ends the scoped override at once and brings earlier instances back (P9). `-1`, `-7` and `-9` keep the cache of the closure, so a dependent keeps the scoped value until the end.
- **`reset()` in the closure**: `-2` and `-8` bring the earlier state back afterwards. In `-3`, `-7` and `-9` it ends all running scoped overrides, and instances built after it stay cached after the closure. In `-1` the scope loses its override but goes on, so instances built after the reset are still dropped at the end.
- **Overlap for the same dependency**: `-1`, `-3`, `-7` and `-9` define that the last one set applies. `-8` calls it undefined in the documentation, although its tests fix the order. `-2` does not support it.
- **Release of instances**: only `-3` releases dropped instances outside of the lock in all paths, which also fixes the crash of the start commit (P14). The others do so only at the end of a closure.
- **Atomic reset**: `-1`, `-3`, `-7` and `-8` clear instances and overrides in one step. `-2` and `-9` keep the two steps of the start commit, so a resolution in between can still cache an old override.

### API

- All six offer the same four static functions named `withOverride`: synchronous and asynchronous, each with a plain and an `onMainActor:` factory. One dependency per call, typed errors, and the closure runs in the isolation of the caller. Switching between the solutions needs no change at the call site.
- Only `-9` marks the result as discardable. Its users get no warning (P23), but also no hint when they forget a result they need.
- `reset()` stays `internal` everywhere. A test that uses only the scoped override needs no `@testable import`.
- `-1` and `-7` rename the internal `OverrideScope` to `Invalidation`, which separates it from the new scopes. The others keep the name next to the scoped override.

### Tests

- `-1`, `-2` and `-7` cover the trap in a live app, the preview context and the wrong type with tests in a separate process, on macOS only. `-3`, `-8` and `-9` have none of these (P24, P25). `-2` also covers these contexts for the existing overrides.
- `-8` tests overlapping closures the most, with both orders of ending and changes in between. `-9` has three such tests, `-1` two, and `-3` and `-7` at least one each. `-2` has none.
- `-3` also adds tests for existing behavior, such as `reset()`, racing builds and what `override` invalidates. This protects the code it rewrote.
- `-9` is the only one with tests that name the loss of state of unrelated dependencies, with a store.

### Documentation

- **Completeness**: `-9` and `-3` name the most limitations. `-9` is the only one that tells P11, P12 and P20 together. `-3` is the only one that tells P22. `-7` is the only one besides `-9` that tells P12.
- **Length**: `-3`, `-7`, `-8` and `-9` have long doc comments, and all six repeat much of the text in the README. Each change of a limitation has to be made twice.
- **Choosing an override**: `-9` has a table, `-2` a short list. The others explain it in prose.
- **Keeping an instance**: `-2`, `-3`, `-7`, `-8` and `-9` say how to keep an instance in the closure, `-2` and `-8` with a code sample. `-1` does not.
- **Main actor**: the README of `-1` and `-7` does not mention the `onMainActor:` form. A user finds it only in the doc comments.
- **`swift test`**: `-3` and `-9` tell that every override traps with `swift test`, which is existing behavior. Users of the others find out by the crash.
- **Serialized tests**: all six correct the test sample of the README to `@Suite(.serialized)`. `-1`, `-2`, `-3`, `-7` and `-9` add that this covers one suite only. `-8` only says that tests have to run serialized, so its users can still run into overlaps between suites.
