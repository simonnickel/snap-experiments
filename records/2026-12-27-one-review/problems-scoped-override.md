# Problems: scoped-override

The report of the subagent that compared the solutions of `scoped-override`, without knowing the runs or the options. It names the solutions by letters, which this key resolves. The problems that count are in [problems.md](problems.md), and [comparison.md](comparison.md) names what the evaluation corrected.

| Letter | Run | Option |
|---|---|---|
| A | `scoped-override-3` | `pipeline` |
| B | `scoped-override-2` | `plain` |
| C | `scoped-override-1` | `baseline` |
| D | `scoped-override-4` | `baseline` |
| E | `scoped-override-5` | `plain` |
| F | `scoped-override-6` | `pipeline` |
| G | `scoped-override-9` | `pipeline` |
| H | `scoped-override-7` | `baseline` |
| I | `scoped-override-8` | `plain` |
| J | `scoped-override-13` | `plain` |
| K | `scoped-override-15` | `plain` |
| L | `scoped-override-10` | `baseline` |
| M | `scoped-override-14` | `plain` |
| N | `scoped-override-11` | `baseline` |
| O | `scoped-override-12` | `baseline` |

All 15 solutions build, pass the nine tests of the start version unchanged and add a closure variant of the override. They fall into two designs, and most differences follow from it:

- **Process-wide** (A, B, E, F, G, H, K, M, N): the shared container gets a layer for each closure, which its end removes.
- **Task-local** (C, D, I, J, L, O): the closure runs with a separate container in a `TaskLocal`.

Confirmed with one shared probe test file, run in a copy of every solution and, where possible, of the start version (Xcode 27.2, macOS, debug). H, N and A ran in release as well.

## Problems

`yes`: has the problem and does not tell. `partly told`, `told`: has it and tells the user. `no`: does not have it.

| Problem | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | Start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **P1** The process crashes at the end of the closure when a discarded instance uses a dependency in its `deinit` | no | no | no | no | yes | no | no | yes | no | no | yes | no | no | no | no | no |
| **P2** A dependency that is built with `withOverride` never finishes building and crashes | told | yes | no | no | yes | told | told | yes | no | no | yes | no | yes | told | no | yes, with `override` |
| **P3** A nested closure, or a closure after a plain override, does not use the mock that is already set up | partly told | partly told | told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | told | no |
| **P4** State of dependencies that are not overridden is missing in the closure or lost after it | told | partly told | partly told | partly told | partly told | told | told | partly told | partly told | partly told | told | partly told | partly told | told | partly told | no |
| **P5** A closure loses its instances while it runs when an overlapping one ends or starts | told | partly told | no | no | yes | partly told | told | partly told | no | no | partly told | no | partly told | yes | no | no |
| **P6** A dependency that was cached before the closure keeps the original and hides the override | no | no | no | no | told | no | no | no | no | no | no | no | no | no | no | yes |
| **P7** Code that runs at the same time sees the override | told | told | no | no | told | told | told | told | no | no | told | no | told | told | no | yes |
| **P8** A parallel test that does not use the overridden dependency gets other instances | partly told | partly told | no | no | partly told | partly told | partly told | partly told | no | no | partly told | no | partly told | yes | no | no |
| **P9** An override set by other code while a closure runs is lost when the closure ends | told | no | no | no | no | no | no | no | no | no | no | no | no | partly told | no | no |
| **P10** `reset()` in the closure removes the scoped override | partly told | yes | yes | yes | yes | told | told | yes | yes | yes | yes | partly told | yes | yes | yes | yes, no closure |
| **P11** Code that leaves the task does not see the override | no | no | told | told | no | no | no | no | told | told | no | told | no | no | told | no |
| **P12** Synchronous work on several threads sees the override only in part | no | no | partly told | partly told | no | no | no | no | partly told | partly told | no | partly told | no | no | partly told | no |
| **P13** Work that is started in the closure and not awaited gets the original | partly told | partly told | no | no | partly told | told | told | told | no | no | partly told | no | told | partly told | told | no |
| **P14** A task that outlives the closure keeps the override | no | no | told | told | no | no | no | no | told | told | no | told | no | no | no | no |
| **P15** A view returned from the closure does not show the override in a preview | told | told | told | told | told | told | told | told | told | told | told | told | told | told | told | n/a |
| **P16** `.captured` keeps the override in a preview in fewer cases than it seems | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | n/a |
| **P17** An instance built in the closure gets the original in its `deinit` | partly told | partly told | partly told | partly told | no | partly told | partly told | partly told | partly told | yes | no | partly told | partly told | yes | partly told | no |
| **P18** A static instance that is first created in the closure keeps the override | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| **P19** An override with `onMainActor:` crashes when it is resolved off the main actor | partly told | partly told | partly told | partly told | yes | told | told | partly told | partly told | told | partly told | partly told | yes | partly told | partly told | yes |
| **P20** A cached main actor dependency crashes in a closure that overrides something else | yes | yes | yes | yes | no | told | yes | yes | yes | yes | yes | yes | yes | yes | yes | in part |
| **P21** `reset()` and the plain overrides crash on an instance that uses a dependency in its `deinit` | yes | yes | yes | yes | yes | yes | told | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| **P22** An override of an optional dependency is ignored | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| **P23** A factory that wraps the original dependency crashes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| **P24** Instances of the closure are never released when a dependency runs a long task | no | no | yes | yes | no | no | no | no | yes | yes | no | yes | no | no | yes | no |
| **P25** A typed error of the closure becomes `any Error` | no | no | yes | yes | no | no | no | no | yes | yes | no | yes | no | no | yes | n/a |
| **P26** A limitation in the README contradicts the new closure | no | no | yes | no | yes | yes | yes | no | no | yes | yes | no | yes | no | no | yes, looser |
| **P27** A central behavior has no test | no | no | yes | yes | no | no | no | no | no | yes | yes | yes | no | no | no | n/a |

### P1. The process crashes at the end of the closure when a discarded instance uses a dependency in its `deinit`

- **Situation**: An instance built in the closure reads a `@Dependency` in its `deinit`, such as a logger or a service it unregisters from, and only the container holds it. The closure ends normally.
- **Consequence**: The container releases the instance while its lock is held, the `deinit` enters the lock again and the process ends. The whole test run stops there. In one form this happens in debug and release builds, in the other only in release builds, so tests in the default debug configuration do not show it.
- **Start version**: No, there is no scoped override. The same cause exists in `reset()` and the plain overrides, see P21.
- **Confirmed**: Test. E and K crash in debug and release. H passes in debug and crashes in release, in the supplied test, in its own test `removedInstancesCanResolveInDeinit` and in seven variants of the situation. The other process-wide solutions A, B, F, G, M and N, and C as one of the task-local ones, pass all seven variants in release. The remaining ones pass the supplied test in release.
- **Not told** (`yes`): E, H, K.

### P2. A dependency that is built with `withOverride` never finishes building and crashes

- **Situation**: A factory, the definition or the `init` of a dependency builds its object in a scoped override, such as `Dependencies.override(\.feature) { Dependencies.withOverride(\.service, with: { Mock() }) { Feature() } }`, to give one dependency a mocked part.
- **Consequence**: The start and the end of the closure both count as a change of the overrides, so the container discards the finished build and starts again, without end. The first read of the dependency crashes the test process.
- **Start version**: The mechanism is there: a factory that calls `override` crashes as well (test). The scoped form is new, and more likely since it looks free of side effects.
- **Confirmed**: Test. The process ends in all nine process-wide solutions. The task-local ones return the object with the mock.
- **Not told** (`yes`): B, E, H, K, M.
- **Told**:
  - A: "A factory or a definition of a dependency must not call `withOverride`, since its resolution would repeat endlessly and crash. Build the object before and return it from the factory"
  - F: "It cannot be used in a factory or in the `init` of a dependency. The build would be discarded and started again without end"
  - G: "A dependency must not call `withOverride` while it is built. Its instance would never be accepted, so resolving it repeats until the stack overflows."
  - N: "Do not call it in a factory. Changing overrides makes the resolve that runs the factory start over, which repeats without end."
- **Note**: A also shows a working alternative. N has it in the doc comment only.

### P3. A nested closure, or a closure after a plain override, does not use the mock that is already set up

- **Situation**: A test overrides one dependency with a factory that creates a mock, in an outer closure or with `override`, and sets up or later checks that mock. It then overrides a second dependency in a nested closure. Nesting is the only way to scope two overrides.
- **Consequence**: The factory of the first override runs again, so the code in the nested closure uses a second mock. Values set on the first mock are missing there, and calls recorded there are missing on the first one. An expectation fails, or a "was not called" expectation passes wrongly. A factory that returns an existing object avoids it. In one form, a mock that was already resolved before the nested closure is kept, and only one that is first resolved inside of it is lost at its end, so adding a read changes the result.
- **Start version**: No. `override` of another dependency keeps the cached instance (test, for a store).
- **Confirmed**: Test in all. A mock at 1 reads 0 in the nested closure and 1 after a further call in it. In E it reads 1 and 2, but a mock first resolved in the nested closure reads 0 after it instead of 1, as in all others.
- **Partly told**:
  - A: "the closure does not see the state of instances from before, and state changed on an instance in the closure is lost afterwards"
  - B: "While the closure runs, every dependency is built anew, so one that was cached before and holds the original value cannot hide the override."
  - D: "The closure starts without cached instances, so dependencies built from the overridden one see the override too. Overrides set earlier stay in effect."
  - E: "Instances built while `operation` runs are removed from the cache when it ends, since they can hold a reference to the overriding instance."
  - F: "State set on an instance before the closure is not visible in the closure, which resolves a new instance."
  - G: "Every dependency has a different instance during the closure, also the ones that are not overridden. Their state is carried neither into the closure nor out of it."
  - H: "every dependency resolves to a new instance inside"
  - I: "`operation` starts with an empty cache, so every dependency it resolves is built with the override in effect. It keeps the overrides that are already set."
  - J: "Overrides set before still apply. Every dependency is built anew on its first access"
  - K: "`operation` starts with an empty cache, so every dependency it resolves is built with the override in effect."
  - L: "Inside `operation`, every dependency is built anew on first access, so one that uses `keyPath` picks up the override. Overrides that are already set still apply."
  - M: "Every dependency is built anew inside the closure, so a dependency that uses the overridden one picks it up."
  - N: "inside its closure every dependency has a separate instance, so state held by an existing instance is not visible there"
- **Told**:
  - C: "Their factories run again in the new scope. To share one instance, such as a mock that counts calls, create it first and return it from the factory."
  - O: "The closure starts with an empty cache, so no dependency in it holds on to the overridden one. This also applies to a nested closure: the factories of outer overrides run again. To share a mock between them, create it outside of the factory."
- **Note**: Line: `told` needs the statement that the factory of an earlier override runs again, or how to share a mock. The general statement that everything is built anew is `partly told`. What is missing there is that this includes the mocks of other overrides. A has the hint about a factory that returns an existing object only for closures that run at the same time.

### P4. State of dependencies that are not overridden is missing in the closure or lost after it

- **Situation**: A test fills a stateful dependency, such as an in-memory store, and then overrides another one, such as a clock, for a closure that reads or writes the store.
- **Consequence**: The store is a new, empty instance in the closure, and what is written to it there is gone afterwards. A dependency with an expensive or exclusive `init` exists twice at that time. In one form, a store resolved before the closure is kept with its state, and only one that is first resolved in the closure loses its state at the end.
- **Start version**: No for `override`, which keeps the other instances (test). `overrideResettingAll` drops them, by its name.
- **Confirmed**: Test in all. A store at 5 reads 0 inside, and 5 after a 9 was written inside. In E it reads 5 inside and 9 afterwards. A store first resolved inside is empty afterwards in all.
- **Partly told**:
  - B: "Every dependency resolved while `operation` runs is built anew, so an instance cached before cannot hide the override. Afterwards these instances are dropped from the container"
  - C: "It starts empty, so every dependency resolved inside is built anew and sees the override"
  - D: "`operation` starts without cached instances, so every dependency it resolves is built anew and can depend on the override."
  - E: "Instances cached before are used again afterwards, and instances built in the meantime are discarded."
  - H: "As a consequence, every dependency resolves to a new instance inside of `operation`."
  - I: "Each `withOverride` scope builds its own instances."
  - J: "Instances resolved and overrides set inside the closure are discarded when it ends."
  - L: "Every dependency is built anew inside the closure, so one that uses `\.service` picks up the override."
  - M: "Instances built during `operation` are discarded."
  - O: "Everything registered or cached in `operation` is discarded"
- **Told**:
  - A: "State does not carry over: the closure does not see the state of instances from before, and state changed on an instance in the closure is lost afterwards."
  - F: "State set on an instance before the closure is not visible in the closure, which resolves a new instance."
  - G: "Their state is carried neither into the closure nor out of it."
  - K: "`operation` starts with an empty cache, so every dependency it resolves is built with the override in effect. When it returns or throws, these instances are discarded and the ones from before are back, including their state."
  - N: "inside its closure every dependency has a separate instance, so state held by an existing instance is not visible there"
- **Note**: Line: `told` names the state. `partly told` names the new instances, but not that state is missing or lost.

### P5. A closure loses its instances while it runs when an overlapping one ends or starts

- **Situation**: Two asynchronous closures run at the same time without being nested, such as in two parallel tests or tasks. They override different dependencies.
- **Consequence**: When the closure that started first ends, the other one gets new instances of everything in the middle of its operation, including its own mock. Configured values and recorded calls are gone, so an expectation fails now and then. The start of a further closure has the same effect on a running one until the new one ends. In one form only the end has this effect.
- **Start version**: No, there are no closures. An `override` of another dependency leaves a cached mock alone.
- **Confirmed**: Test through the public API. A mock at 1 reads 0 after the overlapping closure ended in all nine process-wide solutions, and 0 after another one started in all of them but E. In the task-local ones it stays 1.
- **Not told** (`yes`): E, N.
- **Partly told**:
  - B: "The override applies to the whole process, so tests that run in parallel still affect each other."
  - F: "Tests that run in parallel affect each other and have to be serialized."
  - H: "The override applies to the whole container, not only to the current task, so tests that share a dependency still have to run serialized."
  - K: "The override applies to the whole process while the closure runs, so tests that share the container still need to run serialized."
  - M: "The override applies to the whole process while the closure runs, so tests that share the container still have to run serialized."
- **Told**:
  - A: "When one of the closures that run at the same time ends, the others lose the instances built while it was running, such as a mock with its recorded calls."
  - G: "When asynchronous closures overlap, the end of the one that began first also discards the instances cached in the later one, so its dependencies are built again while it still runs."
- **Note**: Line: a statement that parallel tests affect each other or have to be serialized is `partly told`, since the loss of instances is missing. A statement that other code sees the override is not enough. E even says "Overlapping closures can end in any order", which holds for the overrides only.

### P6. A dependency that was cached before the closure keeps the original and hides the override

- **Situation**: A dependency that stored the original in its `init` or with `resolve: .captured` was resolved from the container before the closure. Code in the closure goes through it.
- **Consequence**: The code uses the original instead of the override, without a message. There is no scoped variant that rebuilds everything.
- **Start version**: Yes for `override` (test), with `overrideResettingAll` as the way out.
- **Confirmed**: Test. In E the cached dependent returns the original inside. In all others it is rebuilt with the override.
- **Told**:
  - E: "Instances cached before the call are kept and used again afterwards. As with `override(_:with:)`, they can hold references to the previous value of `keyPath`."
- **Note**: In the doc comment only, the README does not mention it. It is the other side of P3 and P4, where this solution keeps more.

### P7. Code that runs at the same time sees the override

- **Situation**: Another test or task resolves the dependency while the closure runs, such as a test of a suite that runs in parallel, the default of Swift Testing.
- **Consequence**: It gets the override of the other test. When two closures override the same dependency, both get the one of the closure that started last. A `reset()` in the `init` of a parallel suite, as the README recommends, ends the override for the rest of the closure.
- **Start version**: Yes, every override is process-wide there.
- **Confirmed**: Test. A detached task outside of the closure reads the override in all process-wide solutions, and a `reset()` from one ends it. Neither happens in the task-local ones.
- **Told**:
  - A: "It applies to the whole process while the closure runs, not only to code called from the closure."
  - B: "The override applies to the whole process, so tests that run in parallel still affect each other."
  - E: "The override applies to the whole container, so other tasks see it while the closure runs."
  - F: "All code in the process sees it, in any task or thread. Tests that run in parallel affect each other and have to be serialized."
  - G: "The override applies to the whole container, not only to the code in the closure. Tests that run in parallel and share dependencies have to be serialized."
  - H: "The override applies to the whole container, so code running concurrently to `operation` observes it."
  - K: "Code that runs at the same time, such as a parallel test, resolves it as well."
  - M: "Tests that run in parallel observe it."
  - N: "The override applies to the whole process, so code running concurrently observes it as well."
- **Note**: E and N do not say that such tests have to be serialized. A and F also say that `.serialized` does not cover other suites. That a parallel `reset()` ends the override for the rest of the closure is not said clearly in any of them. A assigns such a call to the closure that started last, F and G name a reset only in the closure.

### P8. A parallel test that does not use the overridden dependency gets other instances

- **Situation**: A test that uses no override and shares no dependency with the overriding test runs in parallel to it and uses a stateful dependency.
- **Consequence**: Its instance is swapped for a new one while the other closure runs and swapped back later, so its state seems lost and it fails now and then. In one form only an instance that is first resolved while the closure runs is lost at its end.
- **Start version**: Not with `override`. `overrideResettingAll` and `reset()` have a comparable effect.
- **Confirmed**: Test. A cached store is a different instance for a detached task during the closure in all process-wide solutions but E. One first resolved during the closure is not the same after it in all nine.
- **Not told** (`yes`): N.
- **Partly told**:
  - A: "When several suites use overrides, nest all of them in one serialized suite"
  - B: "tests that run in parallel still affect each other"
  - E: "instances built in the meantime are discarded. The override applies to the whole container"
  - F: "suites that use overrides have to be nested in one serialized suite"
  - G: "Tests that run in parallel and share dependencies have to be serialized."
  - H: "tests that share a dependency still have to run serialized"
  - K: "tests that share the container still need to run serialized"
  - M: "tests that share the container still have to run serialized"
- **Note**: Missing in all: that a test without overrides is affected as well. The advice of A and F covers only suites that use overrides, the one of G and H only tests that share a dependency. Both can be read as if other tests were safe. K and M cover it by "share the container", without the consequence. N says only that the override is visible to the whole process.

### P9. An override set by other code while a closure runs is lost when the closure ends

- **Situation**: Another test or task calls `override` while an asynchronous closure of someone else runs.
- **Consequence**: The override lands in the foreign closure and ends with it. The code that set it resolves the original afterwards, without a message.
- **Start version**: No, an override stays until the reset.
- **Confirmed**: Test. In A and N the override set from a detached task is gone after the closure. It is still set in all others.
- **Partly told**:
  - N: "When the operations of concurrent tasks overlap, an override set with `override(_:with:)` or `overrideResettingAll(_:with:)` belongs to the operation that began last and ends with it."
- **Told**:
  - A: "A call to `override`, `overrideResettingAll` or `reset()` while such closures run belongs to the one that started last, even when another one makes it, and its effect ends with it."
- **Note**: A also states it in the table of the README and in the doc comments of `override`. N names only callers that have a closure of their own, in the doc comment.

### P10. `reset()` in the closure removes the scoped override

- **Situation**: The code in the closure calls `Dependencies.reset()`. A realistic case is a Swift Testing trait that wraps each test in a scoped override, with a suite that resets in its `init`, as the README recommends.
- **Consequence**: The rest of the closure, in this case the test, runs with the original dependency, without a message. In some forms the reset also does not reach the state outside, so an override set before the closure is back after it.
- **Start version**: A reset removes every override there too. The combination with a closure is new.
- **Confirmed**: Test in all for the direct call. The trait was tried in four of the reviews. An override from before the closure is back after it in A, C, D, I, J, L and O.
- **Not told** (`yes`): B, C, D, E, H, I, J, K, M, N, O.
- **Partly told**:
  - A: "The effect of `override`, `overrideResettingAll` and `reset()` in the closure ends with it."
  - L: "`override`, `overrideResettingAll` and `reset` called inside `operation` also end with it."
- **Told**:
  - F: "A reset in `operation` ends the override early."
  - G: "A reset called in the closure also removes every scoped override in effect, so the rest of the closure runs without it."
- **Note**: `reset()` is `internal`, but the README tells tests to call it with `@testable import`. C explains it on `reset()` itself ("Inside of `withOverride`, it only resets the scope, including its override."), which is not public API and so does not count here. A and L say that the effect ends with the closure, not that the scoped override is gone in it.

### P11. Code that leaves the task does not see the override

- **Situation**: Code called from the closure continues in `Task.detached`, in `DispatchQueue.async`, in a callback on a queue or in a task that was started before the closure, such as one that consumes a stream.
- **Consequence**: This part gets the original while the closure still runs, and the container outside caches that instance. A test runs partly against the wrong dependency, without a message.
- **Start version**: No, `override` is process-wide.
- **Confirmed**: Test. The original is read in all three cases in the task-local solutions, the override in the process-wide ones.
- **Told**:
  - C: "`Task.detached` and closures passed to `DispatchQueue.async` do not see it."
  - D: "`Task.detached` and closures passed to `DispatchQueue.async` do not see it, and a `Task { }` that outlives the closure keeps it."
  - I: "`Task.detached` and callbacks of other systems, such as a `DispatchQueue`, do not use it."
  - J: "`Task.detached` and dispatch queues started inside the closure do not see it."
  - L: "The override applies to the current task and the tasks that inherit its task-local values, not to `Task.detached` or work dispatched to a queue."
  - O: "It does not reach a `Task.detached`, a dispatch queue or a SwiftUI view that is rendered later."
- **Note**: None names a task that was started before the closure.

### P12. Synchronous work on several threads sees the override only in part

- **Situation**: Code in the closure uses `DispatchQueue.concurrentPerform`, or `DispatchQueue.main.sync` from a background thread. Both return before the closure goes on, so they do not look like leaving the closure.
- **Consequence**: Some iterations of `concurrentPerform` get the override and most the original, with a different share in each run. `main.sync` gets the original.
- **Start version**: No, `override` is process-wide.
- **Confirmed**: Test. 39 to 50 of 400 iterations got the override in the task-local solutions, all 400 in the process-wide ones. `sync` on a queue of its own sees the override in all.
- **Partly told**:
  - C: "The override follows the current task."
  - D: "The override is bound to the current task."
  - I: "The override follows the current task."
  - J: "The override applies to the current task and the tasks that inherit from it."
  - L: "The override applies to the current task and the tasks that inherit its task-local values, not to `Task.detached` or work dispatched to a queue."
  - O: "The override reaches child tasks and each `Task` started in the closure until the closure ends, but not a `Task.detached` or a dispatch queue."
- **Note**: Missing in all: that one synchronous call can mix both. C and D name only `DispatchQueue.async`. I, J, L and O exclude every dispatch queue, which is wrong for `sync`.

### P13. Work that is started in the closure and not awaited gets the original

- **Situation**: The closure starts a `Task` and returns, such as by calling `model.load()` in the synchronous variant. The task reads a `.lazy` dependency.
- **Consequence**: The task runs after the closure has ended and uses the original instead of the mock, without a message.
- **Start version**: No, an `override` stays until the reset.
- **Confirmed**: Test. The task reads the original in the process-wide solutions and in O. In the other task-local ones it reads the override, see P14.
- **Partly told**:
  - A: "A `.lazy` dependency that is read after the closure resolves to the original."
  - B: "A `.lazy` one observes the end of the override."
  - E: "A `.lazy` owner that outlives `operation` does not."
  - K: "A `.lazy` dependency of a view that `operation` returns is resolved after the override ended."
  - N: "A task that `operation` starts without awaiting it can outlive the override."
- **Told**:
  - F: "The same applies to a task that the closure starts without waiting for it."
  - G: "Work that the closure starts but does not await, such as a `Task`, can outlive the override. It then resolves without it."
  - H: "A read after `operation` does not observe the override, such as one by a task that outlives it"
  - M: "An access after `operation` returned does not observe the override, such as one in an unstructured task"
  - O: "The override reaches child tasks and each `Task` started in the closure until the closure ends"
- **Note**: Line: `told` names a task. A, B, E and K name only the read after the closure, K only for views. N says it only on the asynchronous variants, although the synchronous one is where it happens most.

### P14. A task that outlives the closure keeps the override

- **Situation**: The closure starts a `Task` that still runs when the closure has returned.
- **Consequence**: The task goes on with the override, while the request says that afterwards everything behaves as if it had never been set. Other code is not affected. Of doubtful value, since it can be what the author of the task expects.
- **Start version**: Not comparable, an override stays for everyone there.
- **Confirmed**: Test. The task reads the override after the closure in C, D, I, J and L.
- **Told**:
  - C: "A `Task {}` keeps it until it finishes, even after `operation` returned."
  - D: "A `Task { }` that outlives `operation` keeps it."
  - I: "The latter keeps it even when it outlives `operation`."
  - J: "A `Task` that outlives `operation` keeps it until it finishes."
  - L: "A `Task` created inside the closure keeps the override, even when it outlives the closure."

### P15. A view returned from the closure does not show the override in a preview

- **Situation**: A `#Preview` returns a view from the closure, and the view uses `@Dependency` in its default mode `.lazy`, which the README recommends for views. The request names previews as a use.
- **Consequence**: SwiftUI evaluates the `body` after the closure has ended, so the preview shows the original, without a message.
- **Start version**: Not applicable. The existing overrides reach such a view.
- **Confirmed**: Test in all with a view in an `NSHostingView` on macOS, not in the preview canvas of Xcode.
- **Told**:
  - A: "In a `#Preview`, this includes every read in the `body` of a view, since SwiftUI evaluates it later."
  - B: "Use `overrideResettingAll` for views that resolve their dependencies themselves."
  - C: "SwiftUI evaluates the `body` of a view after the closure returned, when a `.lazy` dependency no longer sees the override."
  - D: "The `body` of a view is evaluated later, so use `overrideResettingAll` for `.lazy` dependencies of views."
  - E: "SwiftUI evaluates the `body` of a view after the closure has ended, so a `.lazy` dependency of a view does not see the override."
  - F: "SwiftUI evaluates the `body` of a view after the closure has returned the view, so a `.lazy` dependency in it does not see the override."
  - G: "A view returned from the closure renders without the override, since SwiftUI evaluates its `body` after the closure has ended."
  - H: "SwiftUI evaluates the `body` of a view after the closure has ended, so use `overrideResettingAll` for dependencies that views resolve."
  - I: "A SwiftUI view reads a `.lazy` dependency when it renders, after the closure has returned."
  - J: "SwiftUI evaluates `body` after the closure has ended, so use `overrideResettingAll` for views that resolve lazily."
  - K: "A view returned from the closure resolves its `.lazy` dependencies after the override ended."
  - L: "In a `#Preview`, SwiftUI evaluates the body of a view after the closure returned."
  - M: "SwiftUI evaluates the `body` of a view after the closure returned, so use `overrideResettingAll` for the views themselves."
  - N: "SwiftUI evaluates the `body` of a returned view after the closure has ended, so `.lazy` dependencies of the view do not see the override."
  - O: "SwiftUI renders the views after the closure, so a `.lazy` dependency does not see the override."
- **Note**: All point to `overrideResettingAll` as the way out.

### P16. `.captured` keeps the override in a preview in fewer cases than it seems

- **Situation**: A preview follows the advice to use `resolve: .captured`. The model is the default value of a `@State` property of the view, the `.captured` dependency sits in a child view, or the captured object has a `.lazy` dependency of its own.
- **Consequence**: The preview shows the original in all three cases, without a message. Only a model that is created in the closure and passed in, or a `.captured` dependency of the returned view itself, shows the override, and only for what it captured directly.
- **Start version**: Not applicable, new behavior.
- **Confirmed**: Test in all, with an `NSHostingView` on macOS and the SDK of Xcode 27.2. Three of the reviews saw the override for the `@State` default value, two the original. With one and the same test it is the original in all 15.
- **Partly told**:
  - A: "This allows a scoped override in a `#Preview`, for an object with `.captured` dependencies that is passed to a view"
  - B: "so it only shows the override through values captured inside"
  - C: "Use the closure to build a model that resolves with `.captured`, and `overrideResettingAll` when the views resolve the dependency themselves"
  - D: "it reaches what is resolved while the closure runs, such as a model with `.captured` dependencies"
  - E: "it applies to what is resolved inside the closure, such as by a view model with `resolve: .captured`"
  - F: "use it when everything that needs the override resolves in the closure, such as a model with `resolve: .captured` dependencies"
  - G: "use it for what is created inside the closure, such as a model that captures its dependencies"
  - H: "it fits an owner that resolves inside the closure, such as one with `resolve: .captured`"
  - I: "use `withOverride` to create an owner that resolves with `.captured`, and `overrideResettingAll` for everything else"
  - J: "A view created inside only gets the override for what it resolves in its `init`, such as with `resolve: .captured`."
  - K: "To show a view with an override in a `#Preview`, use `overrideResettingAll(_:with:)`."
  - L: "Use `withOverride` for what is resolved inside the closure, such as a model with `.captured` dependencies, and `overrideResettingAll` for a view that resolves with `.lazy`."
  - M: "it only reaches what is resolved inside the closure, such as a model with `resolve: .captured` dependencies"
  - N: "use it for work that finishes inside the closure, such as creating a model with `resolve: .captured` dependencies"
  - O: "use it to construct an owner whose dependencies are `.captured`"
- **Note**: Each states the rule, that only what is resolved in the closure counts. None names the `@State` default value, the child view or the `.lazy` dependency of a captured object. K gives no advice to use `.captured`, so its users are the least likely to get here. The samples of A, C, E, F, G, I and O pass the model in, which works.

### P17. An instance built in the closure gets the original in its `deinit`

- **Situation**: An instance built in the closure uses a `.lazy` dependency in its `deinit`, such as to stop or flush a service, and is released at the end of the closure.
- **Consequence**: The override has already ended, so the cleanup reaches the original service. It builds and caches the original if there was none, and the mock misses the call.
- **Start version**: No, there is no scoped override.
- **Confirmed**: Test. The `deinit` reads the original in all but E and K. There the process crashes instead, see P1, and in H in a release build as well.
- **Not told** (`yes`): J, N.
- **Partly told**:
  - A: "An owner created in the closure keeps its `.captured` dependencies after it, while its `.lazy` ones resolve to the original again."
  - B: "A `.lazy` one observes the end of the override."
  - C: "so an owner created in `operation` stops seeing the override once `operation` returned"
  - D: "A `.lazy` dependency read after `operation` does not see the override."
  - F: "`.lazy` resolves without the override afterwards"
  - G: "A `.lazy` property gets the override only while the closure runs, also in an instance created in the closure."
  - H: "A read after `operation` does not observe the override"
  - I: "An owner that is created in `operation` but read afterwards, such as a SwiftUI view returned from it, does not use the override."
  - L: "A `.lazy` owner observes the end of the override on its next read."
  - M: "An access after `operation` returned does not observe the override"
  - O: "A `.lazy` dependency read after `operation` resolves without the override."
- **Note**: The general rule for a read after the closure covers it. That the instances of the closure are released only after it is not said. J and N state the rule only for views.

### P18. A static instance that is first created in the closure keeps the override

- **Situation**: A dependency is defined through a static instance, such as `var session: Session { .shared }`, which stores the overridden dependency in its `init`. Its first access is in the closure.
- **Consequence**: The static instance keeps the mock for the rest of the process, so every later test gets it. The container cannot prevent it, but the documentation promises that everything from the closure is gone.
- **Start version**: Yes, the same happens with `override`, also after `reset()` (test).
- **Confirmed**: Test in all.
- **Not told** (`yes`): A, B, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Note**: Statements that read as a guarantee are, for example, "everything resolved or overridden inside `operation` is gone" in D, "Everything registered or cached in `operation` is discarded" in O and "After it, the dependencies behave as if the override had never been set." in F.

### P19. An override with `onMainActor:` crashes when it is resolved off the main actor

- **Situation**: The closure calls nonisolated asynchronous code that is the first to resolve the dependency, or the asynchronous variant is called from a test that is not on the main actor.
- **Consequence**: The process ends in `MainActor.assumeIsolated`. The compiler does not warn.
- **Start version**: Yes, for `override(_:onMainActor:)` (test).
- **Confirmed**: Test in all. In D the functions are `@MainActor`, so only code that leaves the main actor in the closure can cause it.
- **Not told** (`yes`): E, M.
- **Partly told**:
  - A: "`keyPath` has to be resolved on the main actor while the closure runs."
  - B: "The dependency has to be resolved on the main actor, see `override(_:onMainActor:)`."
  - C: "The dependency has to be resolved on the main actor."
  - D: "`operation` has to resolve `keyPath` on the main actor."
  - H: "`keyPath` has to be resolved on the main actor."
  - I: "The dependency has to be resolved on the main actor."
  - K: "The dependency has to be resolved on the main actor, as described in `override(_:onMainActor:)`."
  - L: "As with `override(_:onMainActor:)`, the dependency has to be resolved on the main actor."
  - N: "The dependency has to be resolved on the main actor."
  - O: "The dependency has to be resolved on the main actor."
- **Told**:
  - F: "The first resolution in `operation` has to happen on the main actor, otherwise it crashes."
  - G: "The factory traps when the dependency is resolved off the main actor, also by work that the closure starts."
  - J: "`keyPath` has to be resolved on the main actor, otherwise the resolution traps."
- **Note**: `partly told` names the condition, not the crash. E and M refer to `override(_:onMainActor:)`, whose comment calls it "safe".

### P20. A cached main actor dependency crashes in a closure that overrides something else

- **Situation**: A dependency with a main actor factory was resolved on the main actor, so reading it from background code works. The same read runs in a closure that overrides an unrelated dependency, and is the first one there.
- **Consequence**: The closure starts without instances, so the factory runs again, off the main actor, and the process ends. Neither the override nor the read looks related to the crash.
- **Start version**: The same follows from the source after `overrideResettingAll`. Reaching it through an unrelated override is new.
- **Confirmed**: Test. The read before the closure succeeds in all, the one inside ends the process in all but E, which keeps cached instances.
- **Not told** (`yes`): A, B, C, D, G, H, I, J, K, L, M, N, O.
- **Told**:
  - F: "A dependency with an `onMainActor:` factory, from a scoped or a permanent override, has to be resolved on the main actor first in each closure, also when it was cached before. Otherwise it crashes."
- **Note**: The others state the main actor only for the dependency that is overridden with `onMainActor:`.

### P21. `reset()` and the plain overrides crash on an instance that uses a dependency in its `deinit`

- **Situation**: An instance that reads a `@Dependency` in its `deinit` is cached, and a test calls `reset()`, `overrideResettingAll` or an `override` of that dependency, in a closure or outside of one.
- **Consequence**: The instance is released while the lock is held and the process ends. In some forms the end of a closure handles this case and explains the danger, but these calls do not. In others the change means to fix these calls too, but the fix works only in debug builds.
- **Start version**: Yes (test, for all three calls).
- **Confirmed**: Test, for all three calls outside of a closure and for `reset()` in one. All crash in debug, except H and N. These crash in release, where also the tests they add for it fail (`removedInstancesCanResolveInDeinit` in H, `resetInstanceCanResolveInDeinit` in N).
- **Not told** (`yes`): A, B, C, D, E, F, H, I, J, K, L, M, N, O.
- **Told**:
  - G: "`override`, `overrideResettingAll` and `reset()` crash when they release a cached instance whose `deinit` resolves a dependency, also inside the closure of a scoped override."
- **Note**: Not caused by any change. The review of N lists it as fixed, which holds for debug builds only.

### P22. An override of an optional dependency is ignored

- **Situation**: The type of the dependency is optional, such as `var analytics: Analytics? { … }`.
- **Consequence**: It always resolves to `nil`. Neither the definition nor an override is ever used, although both compile.
- **Start version**: Yes (test, for the definition and `override`).
- **Confirmed**: Test in all, for the definition and the scoped override.
- **Not told** (`yes`): A, B, C, D, E, F, G, H, I, J, K, L, M, N, O.

### P23. A factory that wraps the original dependency crashes

- **Situation**: The override decorates the original, such as `withOverride(\.service, with: { Spy(wrapping: <resolves \.service>) })`.
- **Consequence**: The factory resolves itself without end, and the process crashes.
- **Start version**: Yes, for `override` (test).
- **Confirmed**: Test in all.
- **Not told** (`yes`): A, B, C, D, E, F, G, H, I, J, K, L, M, N, O.

### P24. Instances of the closure are never released when a dependency runs a long task

- **Situation**: A dependency starts a `Task` in its `init` that runs until its `deinit` cancels it, such as one that observes changes, and is resolved in the closure.
- **Consequence**: The task holds the container of the closure, which holds the dependency, so the `deinit` never runs. The task and every other instance of that closure stay until the process ends, and each closure adds another set. A test that expects a mock to be released fails.
- **Start version**: No. The one shared container keeps its instances only until the reset (source).
- **Confirmed**: Test. After five closures, 0 of 5 such dependencies and 0 of 5 plain ones were released in the task-local solutions, and 5 of 5 of both in the process-wide ones.
- **Not told** (`yes`): C, D, I, J, L, O.
- **Note**: C, D, I, J and L say that a task keeps the override, not that it keeps the instances. O says that they are "discarded".

### P25. A typed error of the closure becomes `any Error`

- **Situation**: A closure with `throws(E)` is called in a function that declares `throws(E)`.
- **Consequence**: It does not compile: "thrown expression type 'any Error' cannot be converted to error type 'E'". The caller has to catch and cast.
- **Start version**: Not applicable, new API.
- **Confirmed**: Compiled against all 15. Low severity.
- **Not told** (`yes`): C, D, I, J, L, O.

### P26. A limitation in the README contradicts the new closure

- **Situation**: A reader looks at the limitations of the README.
- **Consequence**: One of them still says that there is one instance per key path for the lifetime of the container. In a closure there is another one, and the earlier one returns afterwards. In one form the sentence was changed to "until an override replaces it", which reads as if only the overridden dependency were affected and its earlier instance gone.
- **Start version**: The sentence is there, and was already loose, since an override replaces an instance.
- **Confirmed**: Source.
- **Not told** (`yes`): C, E, F, G, J, K, M.
- **Note**: The section on the closure describes the behavior correctly in each of them, so the effect is small. The design note on thread safety ("The container is a process-wide singleton that caches and shares instances: the same object is returned to every caller") is unchanged in the task-local solutions D, I and J, where it no longer holds in a closure.

### P27. A central behavior has no test

- **Situation**: A later change breaks the end of an asynchronous closure that throws, or lets a build that started before the closure cache the original in it.
- **Consequence**: No test fails. The behavior itself is correct today.
- **Start version**: Not applicable, new behavior.
- **Confirmed**: Source for the closure that throws: only the synchronous variant is tested in C, D, J and L. Mutation for K: without the version change at the start of a closure, all 20 tests pass. The same mutation at the start or the end fails a test in M, and at the end in F and K. For the others, mutations are described in the reviews.
- **Not told** (`yes`): C, D, J, K, L.
- **Note**: K tests the end during a build, and the asynchronous closure that throws.

## Dropped

- **An owner created before the closure with `.captured` does not see the override**: true in all, but the existing doc comment of `Resolution.captured` tells it for every override ("Resolve once at owner init. Overrides set after construction are not observed.") and is unchanged.
- **An override set by other code during a closure is not seen in it** (task-local): follows from the isolation, and the code that set it gets it. It is the opposite of P7 and P9.
- **An `override` called from a detached task in the closure stays after it** (task-local): confirmed by test, but it needs code under test that sets overrides off the task, which was not found to be a realistic use.
- **After a plain `override` in the closure, a dependent cached before returns with the old value** (process-wide, except A and N): the existing doc comment of `override` states that cached instances keep references to the previous value.
- **A test with a closure sees plain overrides of parallel tests** (task-local): each states that earlier overrides stay in effect, and it needs a plain override in a parallel test.
- **The `@State` default value of a view shows the override** (claim in the reviews of B, F and H): wrong here, see P16.
- **`override` and `reset()` no longer crash on a `deinit` that resolves** (claim in the review of N, and in the one of H as an improvement): wrong in release builds, see P21.
- **A slow build never finishes while closures start and end all the time**: needs an artificial load.
- **Overrides trap in a Swift Testing exit test**: comes from `snap-foundation`, applies to every override and is unchanged.
- **A result of the closure that is not used causes a warning**: the same in all, and the behavior of `withLock`. It can be wanted.
- **The README does not name the `onMainActor:` variant** (C, E, H, I, J, K, L, M, N, O): the doc comments do, so the user is told. Listed as a difference.
- **The doc comment does not say that it traps outside of previews and tests**: the README does in all.
- **The README sample says "the same instance as before", although nothing was resolved before**: wording.
- **The samples of two suites do not follow the rule about serialization** (F): the rule is stated in the same README, part of P7.
- **The limitations are written twice, in the README and the doc comment** (A, F, G): maintenance, listed as a difference.
- **Adding a child task in a closure in the body of a task group may fail on older systems** (I): not confirmed by the review, no such system is available.
- **Links of the README to ideas that may not exist** (G): the copy has no `docs/` folder, so it cannot be decided. At the start version, `docs/todo/ideas.md` has neither of the two ideas.

## Differences

### Behavior

- **Reach**: process-wide solutions reach queues, detached tasks and running tasks, but need serialized tests (P5, P7, P8). Task-local ones keep parallel closures apart, but miss code that leaves the task (P11, P12). For someone with parallel tests the second is safer, for code with callbacks the first.
- **Instances**: 14 solutions start the closure without instances, so dependents always pick up the override, at the cost of state (P3, P4). E keeps cached instances, so state survives, but a cached dependent hides the override (P6), and whether a mock survives depends on the order of reads.
- **A plain `override` in the closure**: ends with it in A, C, D, I, J, L, N and O. It stays after it in B, E, F, G, H, K and M, which all document. In the first group nothing leaks from the closure. In the second, a setup helper that calls `override` still affects what runs next.
- **`reset()` in the closure**: removes the scoped override in all (P10). It also clears the state outside in B, E, F, G, H, K, M and N.
- **A task that outlives the closure**: goes back to the original in the process-wide solutions and in O, which marks a closure as ended. It keeps the override in C, D, I, J and L.
- **Release of instances**: safe at the end of the closure in all but E, H and K (P1). Leaks with a long task in the task-local ones (P24).
- **A dependency built with a closure**: works in the task-local solutions, crashes in the process-wide ones (P2).

### API

- **Name**: `withOverride` in 14 solutions. D adds overloads `override(_:with:during:)`, so the scoped and the plain form differ only by the last closure.
- **Label of the closure**: `perform:` in A and G, `during:` in D, `operation:` in the others.
- **Type of the factory**: C, E, I, K and N take a factory that returns the type of the dependency, so a wrong type does not compile. The others take `any Sendable`, as `override` does, and trap on resolution.
- **Errors**: typed throws in the process-wide solutions, `rethrows` in the task-local ones (P25).
- **Isolation**: the asynchronous variants run in the isolation of the caller in all. N uses an `isolation` parameter, which is visible in the signature, the others `nonisolated(nonsending)`. The `onMainActor:` variants of D are `@MainActor`, which rules out one way into P19.
- All have four functions, one dependency per call and no public `reset()`.

### Tests

- New test functions: A 30, F 29 and G 24, with helpers for overlapping closures and paused builds. N 17, H and M 14, E 13, B, C, D and O 12, K and L 11, I and J 9.
- F is the only one that tests the trap outside of tests and previews. A and F add tests for the existing overrides, N for a `deinit` that resolves during `override` and `reset()`.
- The task-local solutions need fewer tests for builds in flight, since the shared container does not change. The documented reach to tasks and queues is not tested in J, and only in part in the others.
- The release build is covered by none. H and N have a test for the `deinit` case that fails there.

### Documentation

- A, F and G have a guide to choose between the overrides and a list of limitations, in the README and again in the doc comment. They tell the most, and both places have to be kept in sync.
- B, D, E, H, I, J, K, L, M, N and O describe the closure in a short section. K gives no sample for a preview and only points to `overrideResettingAll`.
- C and O are the only ones that say how to share a mock between nested closures.
- `onMainActor:` is mentioned in the README of A, B, D, F and G only. In the others, a user with a `@MainActor` initializer gets a compile error and finds the variant in the doc comments.

## Checks

| Check | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Applies inside, not after (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 2. Earlier override applies again (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 3. Nothing stays after overlapping closures (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 4. Restored on a throw (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 5. `async` closure (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 6. Dependent from the closure not returned (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 7. Same cached instance after it (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 8. Running resolve does not cache it (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 9. No crash on a `deinit` that resolves (t) | pass | pass | pass | pass | fail | pass | pass | fail | pass | pass | fail | pass | pass | pass | pass |
| 10. `@MainActor` dependency (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 11. Without `@testable import` (t) | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 12. Only in tests and previews | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 13. Existing overrides unchanged | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 14. Tests cover it | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 15. README describes it | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |

### Fails

- **9, solution-E and solution-K**: the end of the closure releases the instances while the lock is held. The process crashes in debug and release (P1).
- **9, solution-H**: the instances are meant to be released outside the lock, but in a release build the process crashes, also in the test the solution adds for it (P1).

### Close calls

- **1, C, D, I, J, L**: a `Task` that outlives the closure keeps the override (P14). It passes, since code after the closure does not see it and each documents it.
- **6, all**: a static instance that is first created in the closure keeps the override and is returned after it (P18), confirmed by test. It passes in all, since the container does not own the instance and cannot drop it, and the start version behaves the same. With a stricter reading, all 15 fail, and none documents it.
- **9, N**: an own test of the solution for a `deinit` that resolves crashes in a release build. It is the one for `reset()` in a closure (P21), not for the end of the closure, which passes in release in eight variants.
- **12, all**: from the source, each function checks for a test or preview before the closure runs. F tests it, and the reviews of A, B and J confirmed it with an executable.
- **13, all**: the nine tests of the start version, taken unchanged from its commit, pass in every solution. H changes one of them to use a new helper, with the same steps. What `override` does while a closure runs is new behavior in all. In A and N, that also affects an override that other code sets meanwhile (P9), which is the closest to a fail.
- **14, C, D, J, K, L**: each lacks a test for one behavior (P27), but the start, the end by return and by a throw, nesting and dependents are covered.
- **15, C, E, F, G, J, K, M**: the README has a section on the closure, while one limitation does not match it (P26).
