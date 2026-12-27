# Problems: scoped-override

The report of the subagent that compared the solutions of `scoped-override`, without knowing the runs or the options. It names the solutions by letters, which this key resolves. The ratings and the count are in [comparison.md](comparison.md).

| Letter | Run | Option |
|---|---|---|
| A | `scoped-override-2` | `plain` |
| B | `scoped-override-1` | `baseline` |
| C | `scoped-override-3` | `baseline` |
| D | `scoped-override-4` | `plain` |
| E | `scoped-override-5` | `baseline` |
| F | `scoped-override-6` | `plain` |
| G | `scoped-override-8` | `plain` |
| H | `scoped-override-7` | `baseline` |
| I | `scoped-override-9` | `baseline` |
| J | `scoped-override-10` | `plain` |

How it was checked: a probe program ran each situation in a process of its own, for every solution and the start version, in the preview context and in a debug build. The own tests of every solution pass with `xcodebuild test` on macOS without compiler warnings. Call sites were type-checked in Swift 6 mode.

- **Container per closure** in a `TaskLocal`: A, C, D, F and G. C also marks the container as ended.
- **Layers in the shared container** with an empty cache: E, H and I.
- **Entries in the shared container** that keep other cached instances: B, which tracks what each instance was built with, and J, which adds a layer that falls through to the one below.

## Problems

`yes`: has it and does not tell. `no`: does not have it. Start: whether the start version has it.

| | Problem | A | B | C | D | E | F | G | H | I | J | Start |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | State set up before the closure is missing inside | partly told | no | told | partly told | told | partly told | partly told | told | partly told | no | no |
| P2 | State or calls recorded inside are missing after the closure | partly told | no | partly told | partly told | partly told | partly told | partly told | told | partly told | partly told | no |
| P3 | A dependency cached before keeps using the original value inside | no | told | no | no | no | no | no | no | no | told | yes |
| P4 | Code that leaves the task does not see the override | told | no | told | told | no | told | told | no | no | no | no |
| P5 | The override is visible to the whole process | no | told | no | no | told | no | no | told | told | told | yes |
| P6 | An `override` from work that left the task stays after the closure | yes | no | told | yes | no | yes | yes | no | no | no | comparable |
| P7 | An `override` in the closure stays after it | no | told | told | no | told | no | no | told | told | yes | yes |
| P8 | Views returned to a `#Preview` do not see the override | told | told | told | told | told | told | told | told | told | told | n/a |
| P9 | A dependency below a captured one falls back after the closure | partly told | partly told | told | partly told | partly told | partly told | partly told | partly told | partly told | partly told | no |
| P10 | A task that outlives the closure keeps the override | told | no | told | told | no | told | told | no | no | no | n/a |
| P11 | A task that outlives the closure loses the override | no | partly told | told | no | told | no | no | told | told | partly told | no |
| P12 | A dependency with a long-running task is never released | partly told | no | no | partly told | no | partly told | partly told | no | no | no | no |
| P13 | An unrelated override makes a main actor dependency trap | yes | no | yes | yes | yes | yes | yes | partly told | yes | yes | partly |
| P14 | An `onMainActor:` override traps when first resolved off the main actor | partly told | partly told | told | told | told | partly told | yes | told | told | yes | yes |
| P15 | A scoped override in a factory or `init` does not work | no | told | no | no | told | no | no | told | partly told | yes | comparable |
| P16 | A factory that resolves its own key crashes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| P17 | An optional dependency always resolves to `nil` | yes | no | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| P18 | The end of the closure crashes on a `deinit` that resolves | no | no | no | no | no | no | no | no | no | yes | n/a |
| P19 | `override` or `reset()` crashes on a `deinit` that resolves | yes | told | told | yes | yes | yes | yes | told | yes | yes | yes |
| P20 | An overlapping closure replaces the instances of a running one | no | no | no | no | partly told | no | no | partly told | partly told | yes | no |
| P21 | Unrelated closures repeat a running build | no | partly told | no | no | partly told | no | no | partly told | no | yes | yes |
| P22 | A build that spans a start or end returns an instance nobody else gets | no | no | no | no | no | no | no | no | told | no | no |
| P23 | A resolve can miss an `override` set during its build | no | no | no | no | no | no | no | no | told | no | no |
| P24 | An object that stored the override is returned after the closure | yes | partly told | partly told | yes | partly told | partly told | partly told | told | partly told | partly told | yes |
| P25 | The documentation promises a consistent graph that does not always hold | yes | no | yes | yes | yes | yes | yes | yes | yes | no | behavior |
| P26 | A weak reference to a dependency is lost after the closure | yes | partly told | partly told | yes | partly told | partly told | partly told | partly told | partly told | partly told | no |
| P27 | An override left by another test applies in the closure | partly told | partly told | told | partly told | partly told | partly told | partly told | told | partly told | partly told | yes |
| P28 | A dependent returns stale after an `override` in the closure | no | no | partly told | no | partly told | no | no | partly told | partly told | no | partly |
| P29 | An instance stays overridden when its factory resolves on another thread | no | told | no | no | no | no | no | no | no | no | n/a |
| P30 | `reset()` in the closure does not leave a clean container | yes | no | no | yes | no | yes | yes | no | no | no | no |
| P31 | The README samples of two suites can run in parallel to each other | no | no | no | no | partly told | no | no | partly told | told | no | no |
| P32 | Typed errors are erased | yes | no | no | yes | no | yes | yes | no | no | no | n/a |
| P33 | A stored `Dependencies.Factory` cannot be passed | yes | yes | no | yes | yes | no | no | no | no | no | no |
| P34 | The usual call shape does not compile for a `@MainActor` initializer | partly told | told | told | partly told | told | partly told | partly told | told | partly told | partly told | yes |
| P35 | A `@MainActor` closure without `await` does not compile elsewhere | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | n/a |
| P36 | An unused result gives a warning | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | n/a |
| P37 | Overrides trap where the test context is not detected | yes | partly told | partly told | yes | partly told | yes | yes | yes | yes | yes | yes |
| P38 | The statement about queues is not exact | yes | no | no | yes | no | yes | no | no | no | no | n/a |
| P39 | The README still describes one instance and one container | yes | yes | no | no | no | yes | no | no | no | yes | no |
| P40 | Main guarantees are not covered by the tests | yes | no | no | yes | no | yes | yes | no | no | no | n/a |

### P1: State set up before the closure is missing inside

- **Situation**: A test fills a store or configures a mock through the container, then overrides another dependency for a closure. Also with a mock of an outer scoped override or of `override`, which is the case when several dependencies are overridden by nesting.
- **Consequence**: The closure gets a new, empty instance, so a result is wrong without an error. A factory that returns an instance created outside avoids it.
- **Confirmed**: test, for an unrelated dependency, a mock of an outer closure and a mock of `override`. B and J see the count of 1 from before, the others 0.
- **Start version**: no. `override` keeps the instances of other keys, `overrideResettingAll` drops them.
- **Told**:
  - A (partly told): "The scope starts with the current overrides, but without cached instances. Every dependency resolved in `operation` is a new instance, so none refers to the previous value of `keyPath`."
  - C (told): "The state of an instance cached before is not visible."
  - D (partly told): "The instances cached outside are not visible inside and are unchanged afterwards."
  - E (told): "A dependency that is not overridden also gets a new instance, without state set on the earlier one."
  - F (partly told): "The operation starts with the overrides that are set around it, but without their cached instances. Every dependency it resolves is built anew"
  - G (partly told): "The scope starts with the overrides in effect around it, but without cached instances. Every dependency resolved inside is built anew"
  - H (told): "State set before the closure can be missing on it, and its own state is lost after the closure. A mock resolved in both an outer and a nested closure does not see all calls on one instance."
  - I (partly told): "a dependency unrelated to `keyPath` can also be a new instance during `operation` and another one after it."
- **Missing where partly told**: that state set before is missing. Only H names the mock of an outer closure, and no solution names the way around it.
- **Note**: `told` requires that the text names the state, not only the instance.

### P2: State or calls recorded inside are missing after the closure

- **Situation**: Code in the closure writes to a store or calls a mock that is not the overridden dependency of this closure, and the test checks it after the closure. Also with a mock of an outer closure.
- **Consequence**: The check sees an instance without the change. A test fails, or passes for the wrong reason.
- **Confirmed**: test. In J it happens when the instance is first resolved inside, one that was resolved before is kept. In B only an instance that was built with the override is discarded, which it tells ("Instances that were built with the override are discarded, also those of other dependencies.").
- **Start version**: no
- **Told**:
  - A (partly told): "The instances cached before are back once `operation` ends, whether it returns or throws."
  - C (partly told): "When the closure returns or throws, the override and the instances are gone, and the dependencies cached before are in use again."
  - D (partly told): "The instances cached outside are not visible inside and are unchanged afterwards."
  - E (partly told): "Instances built in the closure are discarded, also those of dependencies that do not use the override."
  - F (partly told): "After the operation returns or throws, those instances are discarded and the instances and overrides from before are in effect again."
  - G (partly told): "the instances and overrides from before are in effect again, and those made inside the scope are dropped"
  - H (told): "State set before the closure can be missing on it, and its own state is lost after the closure."
  - I (partly told): "instances built during `operation` are dropped."
  - J (partly told): "Instances first built during `operation` are discarded, since they may reference the overridden dependency."
- **Missing where partly told**: that state or recorded calls are lost with the instance.

### P3: A dependency cached before keeps using the original value inside

- **Situation**: A dependency stored the overridden one in its `init` and was resolved before the closure.
- **Consequence**: The code in the closure works with the original value through it, although the override is active. There is no scoped counterpart to `overrideResettingAll`.
- **Confirmed**: test
- **Start version**: yes, with `override`. `overrideResettingAll` avoids it.
- **Told**:
  - B (told): "A dependency that was cached before keeps using the original value it stored."
  - J (told): "cached instances of other dependencies stay in use during `operation`, including any reference they captured to the previous value of `keyPath`."

### P4: Code that leaves the task does not see the override

- **Situation**: Code under test resolves in `Task.detached`, `DispatchQueue.async` or a callback on another thread.
- **Consequence**: It gets the original dependency without a hint, so a test can use the real service.
- **Confirmed**: test for `Task.detached` and `DispatchQueue.async`. System callbacks: source.
- **Start version**: no, `override` applies to the whole process
- **Told**:
  - A (told): "`Task.detached` and closures dispatched to a `DispatchQueue` do not see it."
  - C (told): "Work that does not, such as a detached task or a block passed to `DispatchQueue.async`, can be treated as running outside the closure."
  - D (told): "It does not reach code that does not inherit task-local values, such as `Task.detached` or a dispatch queue."
  - F (told): "`Task.detached` and work dispatched to a queue do not observe the override."
  - G (told): "Other work that runs concurrently does not see the override. This includes a `Task.detached` and a block dispatched asynchronously to a queue in `operation`."

### P5: The override is visible to the whole process

- **Situation**: Two tests run in parallel, such as in two suites, and one overrides a dependency the other one resolves.
- **Consequence**: A test resolves the mock of another one. A `reset()` of one test also ends the scoped override of the other.
- **Confirmed**: test, a detached task that is independent of the closure resolves the override
- **Start version**: yes
- **Told**:
  - B (told): "Tests cannot run in parallel when one of them overrides a dependency that another one resolves, directly or through another dependency."
  - E (told): "Tests that share the container have to run serialized."
  - H (told): "Concurrent code outside the closure sees it, so tests that share the container have to run serialized."
  - I (told): "Tests that share the container therefore have to run serialized."
  - J (told): "The override is visible process-wide while the closure runs, so tests that share a dependency still cannot run in parallel."
- **Note**: B, E, H and I also explain that `.serialized` does not cover other suites. J does not.

### P6: An `override` from work that left the task stays after the closure

- **Situation**: Code in the closure calls `override` in `Task.detached` or on a queue.
- **Consequence**: It has no effect in the closure and changes the shared container, so it is active after the closure. A, D, F and G state in general that such calls end with the closure.
- **Confirmed**: test
- **Start version**: comparable, every override stays there. New is that it has no effect in the closure.
- **Told**:
  - C (told): "This applies to what it resolves and to its calls to `override(_:with:)`, `overrideResettingAll(_:with:)` or `reset()`."
- **Note**: Unlikely in practice. In the solutions with `no`, the call works like any other `override` in the closure, see the next problem.

### P7: An `override` in the closure stays after it

- **Situation**: The closure, or a helper it calls, uses `override` or `overrideResettingAll`, also for the scoped key.
- **Consequence**: The dependencies do not return to the state before the closure, and what runs next is affected.
- **Confirmed**: test
- **Start version**: yes, every override stays
- **Told**:
  - B (told): "All other instances and overrides stay, including those added by `operation`."
  - C (told): "Made in the closure, they apply in it and stay in effect after it."
  - E (told): "An `override`, `overrideResettingAll` or `reset()` called in the closure keeps its effect."
  - H (told): "They replace a scoped override of the same key path and stay in effect after the closure."
  - I (told): "An override set with `override(_:with:)` or `overrideResettingAll(_:with:)` in `operation` stays after it."
- **Note**: A deliberate decision in each of them. J states it only on the internal method of the container.

### P8: Views returned to a `#Preview` do not see the override

- **Situation**: `#Preview` wraps `ContentView()` in the closure, and a view reads a `.lazy` dependency, the default.
- **Consequence**: The preview shows the original dependency. Only `.captured` dependencies and setup work in the closure are covered.
- **Confirmed**: test for a `.lazy` read after the closure. The evaluation of `body` by SwiftUI: source.
- **Start version**: does not apply, `overrideResettingAll` covers it
- **Told**:
  - A (told): "This includes SwiftUI views, whose `body` is evaluated after `operation` returned them."
  - B (told): "SwiftUI evaluates the `body` of a view after the closure returned the view, so a `.lazy` dependency does not see a scoped override there."
  - C (told): "SwiftUI evaluates the `body` of a view after the closure of a preview has returned, so a `.lazy` property read there does not see the override."
  - D (told): "A returned view evaluates its `body` after the closure, so its `.lazy` dependencies need `overrideResettingAll`."
  - E (told): "Wrapping a view in the closure does not affect what its `body` reads, since SwiftUI evaluates the `body` after the closure has ended."
  - F (told): "SwiftUI evaluates the body of a view after the closure has returned, so a `.lazy` dependency of the view itself does not observe the override."
  - G (told): "A `.lazy` dependency of a view is resolved when SwiftUI evaluates its `body`, after the closure has returned."
  - H (told): "What is resolved after the closure does not get the override, such as by a view that is created in the closure and resolves with `.lazy` when it is rendered"
  - I (told): "SwiftUI evaluates the `body` of a view after the closure has returned, so the scoped override does not cover the rendering."
  - J (told): "A view returned from the closure to `#Preview` evaluates its body after the closure, when the override has ended."

### P9: A dependency below a captured one falls back after the closure

- **Situation**: A model is created in the closure of a preview with a `.captured` dependency, as the documentation recommends. That dependency has a `.lazy` dependency of its own, which is the overridden one.
- **Consequence**: After the closure the model uses the original value for the nested dependency, so a preview shows a mix.
- **Confirmed**: test
- **Start version**: no, the override stays there
- **Told**:
  - A (partly told): "An owner created there resolves a `.lazy` dependency without the override when it reads it later."
  - B (partly told): "SwiftUI evaluates the `body` of a view after the closure returned the view, so a `.lazy` dependency does not see a scoped override there."
  - C (told): "Only the captured instance is kept. A `.lazy` property inside of it, such as when `ServicePreview` uses another dependency, resolves from outside the closure when it is read later."
  - D (partly told): "A `.lazy` dependency read after `operation` resolves without the override."
  - E (partly told): "A `.lazy` dependency that is read after the closure has ended does not use the override"
  - F (partly told): "A `.lazy` `@Dependency` that is read after the operation does not observe the override, even if its owner was created inside."
  - G (partly told): "A `.lazy` one resolves on every read, so it sees the override only while `operation` runs."
  - H (partly told): "What is resolved after the closure does not get the override, such as by a view that is created in the closure"
  - I (partly told): "An owner created in `operation` that outlives it keeps the overriding instance."
  - J (partly told): "An owner created in `operation` that outlives it keeps the overridden value only with `resolve: .captured`."
- **Missing where partly told**: that this also affects the dependencies of a captured instance, so capturing in the model is not enough.

### P10: A task that outlives the closure keeps the override

- **Situation**: The closure starts a `Task { }`, also indirectly, and does not await it.
- **Consequence**: The task uses the override for as long as it runs, while other code no longer does.
- **Confirmed**: test. In C only a `withOverride` closure that runs in such a task keeps it, confirmed by a test of the solution.
- **Start version**: does not apply
- **Told**:
  - A (told): "A `Task { }` that outlives `operation` keeps the override."
  - C (told): "An inner closure that started before the outer one ended keeps the outer override until it ends itself."
  - D (told): "even if that task outlives `operation`"
  - F (told): "A `Task {}` that outlives the operation keeps the override."
  - G (told): "A `Task` created in `operation` keeps the scope, even when it outlives `operation`."

### P11: A task that outlives the closure loses the override

- **Situation**: The same task, or a model that starts one in its `init`, resolves only after the closure has ended.
- **Consequence**: It gets the original dependency, depending on timing.
- **Confirmed**: test
- **Start version**: no
- **Told**:
  - B (partly told): "Once `operation` returns or throws, the container behaves as if the override had never been set."
  - C (told): "A task that outlives the closure resolves from outside once the closure has ended."
  - E (told): "such as in a `Task` that the closure starts but does not await. Await such work in an asynchronous closure."
  - H (told): "or by a task that outlives the closure."
  - I (told): "A task that outlives `operation` no longer sees the override for resolutions it starts afterwards."
  - J (partly told): "An owner created in `operation` that outlives it keeps the overridden value only with `resolve: .captured`."
- **Missing where partly told**: a mention of tasks.

### P12: A dependency with a long-running task is never released

- **Situation**: A dependency starts a `Task` in its `init` that runs while `self` exists. It is resolved in the closure.
- **Consequence**: The task keeps the container of the closure, which keeps the instance. Each closure leaves one more running instance with the override, also after `reset()`.
- **Confirmed**: test. 5 closures leave 5 live instances, 0 in C, E, H, I and J. In B 1, the regularly cached one.
- **Start version**: no. The shared container keeps one instance until a reset.
- **Told**:
  - A (partly told): "A `Task { }` that outlives `operation` keeps the override."
  - D (partly told): "even if that task outlives `operation`"
  - F (partly told): "A `Task {}` that outlives the operation keeps the override."
  - G (partly told): "A `Task` created in `operation` keeps the scope, even when it outlives `operation`."
- **Missing where partly told**: that the instances of the closure stay alive with it.

### P13: An unrelated override makes a main actor dependency trap

- **Situation**: A dependency that has to be built on the main actor, by `override(_:onMainActor:)` or `assumeIsolated` in its definition, was built there and is then used from another thread. The same code runs in a closure that overrides something else, or after a closure in which it was first built.
- **Consequence**: It is built again off the main actor, and `MainActor.assumeIsolated` ends the process.
- **Confirmed**: test for both cases. J traps only after the closure, the others in both cases.
- **Start version**: only by `overrideResettingAll` or `reset()` (source)
- **Told**:
  - H (partly told): "A dependency that has to be built on the main actor is built again during the closure, even when it was already built before it or in an outer scope. This traps when it is first resolved off the main actor."
- **Missing where partly told**: that it also traps after the closure.
- **Note**: The notes of the other solutions name only the overridden dependency.

### P14: An `onMainActor:` override traps when first resolved off the main actor

- **Situation**: A test that is not on the main actor, or background work in the closure, is the first to resolve the dependency.
- **Consequence**: The process ends. The call compiles without a warning.
- **Confirmed**: test
- **Start version**: yes
- **Told**:
  - A (partly told): "The dependency has to be resolved on the main actor."
  - B (partly told): "The dependency has to be resolved on the main actor, see `override(_:onMainActor:)`."
  - C (told): "has to be on the main actor, otherwise it traps."
  - D (told): "The dependency has to be resolved on the main actor, otherwise the factory traps."
  - E (told): "The factory of the `onMainActor` variant traps when the dependency is first resolved off the main actor."
  - F (partly told): "The dependency has to be resolved on the main actor."
  - H (told): "Traps when the dependency is first resolved off the main actor during the closure."
  - I (told): "so resolving `keyPath` off the main actor while `operation` runs traps"
- **Missing where partly told**: that it traps otherwise.
- **Note**: G and J only refer to `override(_:onMainActor:)`, which calls the wrapping "safe because overrides in `#Preview` and `@MainActor` test methods always execute on the main actor".

### P15: A scoped override in a factory or `init` does not work

- **Situation**: A dependency is built with a replaced part: `override(\.feature) { Dependencies.withOverride(\.mock) { Mock() } operation: { Feature() } }`.
- **Consequence**: B traps with a clear message. E, H and J build again without end until the process dies. I returns a new instance for each read, so state is lost. In A, C, D, F and G it works.
- **Confirmed**: test. E, H and J were stopped after 300 builds of one resolve, I returns two instances for two reads.
- **Start version**: comparable for `override` in a factory (tested with a call there)
- **Told**:
  - B (told): "It traps when it is called while a dependency is built, such as in an `init`."
  - E (told): "Each call makes the container discard the instance and build it again, which never ends."
  - H (told): "Each build would invalidate itself and be repeated until the process crashes."
  - I (partly told): "After the start or end of a scoped override, also by a reset, the value is returned without caching it."
- **Missing where partly told**: that this applies to a scoped override in the factory itself, where every read builds again. The text describes a race.

### P16: A factory that resolves its own key crashes

- **Situation**: An override wraps the current value: `withOverride(\.service) { Logging(service) }` with a lazy `service`.
- **Consequence**: Endless recursion and a stack overflow without a message. Resolving the value before the call avoids it.
- **Confirmed**: test, also for `override`
- **Start version**: yes

### P17: An optional dependency always resolves to `nil`

- **Situation**: `var tracker: Tracker? { ... }`, overridden or not.
- **Consequence**: Neither the definition nor the override is ever built.
- **Confirmed**: test. B resolves both correctly, since it unwraps the cache entry before the cast.
- **Start version**: yes, the lookup is unchanged

### P18: The end of the closure crashes on a `deinit` that resolves

- **Situation**: An instance first built in the closure reads a `@Dependency` in its `deinit`, and the container holds the last reference.
- **Consequence**: The process is killed at the end of the closure, since the instance is released while the lock is held.
- **Confirmed**: test, the process is killed (SIGKILL). The recursive lock as cause: source, and the crash given in the checks.
- **Start version**: does not apply. The same flaw exists for `override` and `reset()`, see the next problem.

### P19: `override` or `reset()` crashes on a `deinit` that resolves

- **Situation**: `override`, `overrideResettingAll` or `reset()` releases such an instance, in or outside of a closure.
- **Consequence**: The process is killed.
- **Confirmed**: test for `override` outside and inside a closure and for `reset()` inside
- **Start version**: yes
- **Told**:
  - B (told): "A dependency that resolves another one in its `deinit` crashes when `override`, `overrideResettingAll` or `reset()` discards its last reference."
  - C (told): "Kills the process if it releases an instance whose `deinit` resolves a dependency."
  - H (told): "crashes when it discards an instance whose `deinit` resolves a dependency, also one built during the closure."
- **Note**: E and I know the cause, as their source comments show, and avoid it only at the end of the closure.

### P20: An overlapping closure replaces the instances of a running one

- **Situation**: Two closures for different dependencies overlap in two tasks, and one starts or ends while the other one runs.
- **Consequence**: The running closure gets a second instance of its own mock, so recorded calls are missing. The override itself stays correct.
- **Confirmed**: test. When the earlier closure ends: E, H, I and J. When the later one starts: E, H and I. B keeps both.
- **Start version**: no
- **Told**:
  - E (partly told): "the end of an earlier one discards the instances built in the later ones, so these get new instances while they run."
  - H (partly told): "the end of the earlier one also discards the instances of the later one, so the later one can have a second instance of its override."
  - I (partly told): "it caches instances separately for each combination of active scoped overrides."
- **Missing where partly told**: in E and H that the start of a closure has the same effect on the one that runs already. In I that a running closure loses its instance, instead it says that this "gives the right result".
- **Note**: J says only that overlapping scopes "can end in any order without leaving an override behind". The reason is in an internal comment.

### P21: Unrelated closures repeat a running build

- **Situation**: One thread builds a dependency while another one starts or ends a closure for a key the build does not use.
- **Consequence**: The instance is built again, with the side effects of its `init`. With closures that start and end more often than the build takes, the resolve does not return.
- **Confirmed**: test. One closure during a build of 20 ms leads to 2 builds. With a closure about every 2 ms the resolve had not returned after 2 s and 73 to 83 builds.
- **Start version**: yes, for `override` during a build. More likely now, since a closure counts twice and is meant to be used often.
- **Told**:
  - B (partly told): "The start and the end of a scoped override count as well."
  - E (partly told): "an override that is set or ends while a build is in flight bumps a version counter; the in-flight build detects the mismatch at commit and re-resolves"
  - H (partly told): "The start and the end of a scoped override bump the counter as well."
- **Missing where partly told**: that an unrelated key is enough and that the build can repeat without a bound.

### P22: A build that spans a start or end returns an instance nobody else gets

- **Situation**: The same situation as in the previous problem.
- **Consequence**: The caller keeps an instance that is not cached. A `.captured` owner and the rest of the process use different instances.
- **Confirmed**: test
- **Start version**: no
- **Told**:
  - I (told): "converge on a single cached instance, unless a scoped override starts or ends during the build."

### P23: A resolve can miss an `override` set during its build

- **Situation**: A build runs, `override` replaces its factory, then an unrelated closure starts or ends before the build finishes.
- **Consequence**: The resolve returns the instance of the replaced override. It is not cached. A narrow race.
- **Confirmed**: test ("First" instead of "Second")
- **Start version**: no, it builds again
- **Told**:
  - I (told): "After an unscoped override or a reset, the dependency is built again, unless a scoped override started or ended as well."

### P24: An object that stored the override is returned after the closure

- **Situation**: A cached dependency reads the overridden one in the closure for the first time and stores it, such as in a `lazy var`. Or a definition returns a static instance, such as `Owner.shared`, that is first touched in the closure.
- **Consequence**: The container returns the object again after the closure, with the override in it. A static instance keeps it also after `reset()`. This breaks "as if the override had never been set". Hard to avoid, so a note would be enough.
- **Confirmed**: test for both. In B and J the container itself returns the cached object in the closure. In the others the object has to be held from before.
- **Start version**: yes, in the same way for `override`
- **Told**:
  - B (partly told): "A `resolve: .captured` property or a stored reference keeps the overridden instance after `operation`."
  - C (partly told): "An instance that is still referenced, such as by a property with `resolve: .captured`, stays as it is."
  - E (partly told): "One that was captured in the closure still uses the override afterwards."
  - F (partly told): "A `.captured` one created inside keeps the override."
  - G (partly told): "An owner that uses `resolve: .captured` and is created in `operation` keeps the override."
  - H (told): "An instance created before the closure that resolves the dependency during it and stores the value, such as in a `lazy var`, keeps the overridden value. When it was cached before, the container returns it again after the closure."
  - I (partly told): "A value captured with `resolve: .captured` or stored by its owner stays what it is, when `operation` starts and when it ends."
  - J (partly told): "An owner created in `operation` that outlives it keeps the overridden value only with `resolve: .captured`."
- **Missing where partly told**: that the container itself can return such an object after the closure.

### P25: The documentation promises a consistent graph that does not always hold

- **Situation**: `override(\.dependent) { existing }` returns an object created before, or a definition returns a static instance, and the closure overrides a dependency this object stored.
- **Consequence**: The object uses the original value in the closure, although the text says that everything is built anew.
- **Confirmed**: test. All solutions behave this way. B and J promise nothing else.
- **Start version**: the behavior yes, the statements are new. `overrideResettingAll` has a similar one.
- **Note**: The statements of A, F and G are quoted under P1. C: "every dependency it resolves reflects the override". D: "Every dependency resolved in it is built anew, so none holds a reference to a value from before the override." E: "No instance from before the closure is used in it." H: "so the override also reaches dependencies that were cached before". I: "A dependency that resolves the overridden one in its `init` is built with the override, even when it was cached before." Rare.

### P26: A weak reference to a dependency is lost after the closure

- **Situation**: The closure returns an object that references a dependency weakly and relies on the container to keep it.
- **Consequence**: The reference becomes `nil`, so callbacks stop silently.
- **Confirmed**: test. In B only for an instance that was built with the override, in the others also for an unrelated one.
- **Start version**: no, until the next `override` or reset of the key
- **Told**:
  - B (partly told): "Instances that were built with the override are discarded"
  - C (partly told): "the override and the instances are gone"
  - E (partly told): "Every instance built in the closure is discarded at its end"
  - F (partly told): "those instances are discarded"
  - G (partly told): "those made inside the scope are dropped"
  - H (partly told): "The end of a scope discards its cache"
  - I (partly told): "instances built during `operation` are dropped"
  - J (partly told): "Instances first built during `operation` are discarded"
- **Missing where partly told**: that the closure releases them, so a returned object has to hold them. Rare.

### P27: An override left by another test applies in the closure

- **Situation**: Another test called `override` without a reset. A test that uses only the scoped override runs after it.
- **Consequence**: The test is not isolated from it for the other dependencies.
- **Confirmed**: test
- **Start version**: yes, for all resolutions
- **Told**:
  - A (partly told): "The scope starts with the current overrides"
  - B (partly told): "All other instances and overrides stay"
  - C (told): "Overrides set before the closure apply as well, including one that another test left behind."
  - D (partly told): "which starts with the current overrides"
  - E (partly told): "An override set with `override` or `overrideResettingAll` stays for the next test."
  - F (partly told): "The operation starts with the overrides that are set around it"
  - G (partly told): "The scope starts with the overrides in effect around it"
  - H (told): "An override that another test has set with `override(_:with:)` or `overrideResettingAll(_:with:)` still applies to the other dependencies, until the container is reset."
  - I (partly told): "Tests share state, so call `Dependencies.reset()` between tests"
  - J (partly told): "Tests share state, so call `Dependencies.reset()` between tests"
- **Missing where partly told**: that this includes overrides of other tests.
- **Note**: A makes it more likely with the advice "run a whole test inside `withOverride` or call `Dependencies.reset()` between tests", which holds only when no test uses `override`.

### P28: A dependent returns stale after an `override` in the closure

- **Situation**: A dependent of `\.service` is cached. A closure for another dependency calls `override(\.service)`, which stays.
- **Consequence**: In the closure the dependent uses the new service, after it the cached dependent with the old one returns, while `\.service` is the new one.
- **Confirmed**: test
- **Start version**: partly. The dependent is stale from the start there, which `override` documents. In B and J it is the same.
- **Told**:
  - C, E, H, I (partly told): "Cached instances of other dependencies are preserved — including any references they captured to the previous value of `keyPath`"
- **Missing where partly told**: that the dependent changes between the closure and afterwards. The quote is the existing comment of `override`. Rare.

### P29: An instance stays overridden when its factory resolves on another thread

- **Situation**: The `init` of a dependency resolves the overridden one on another thread and waits. It is first built in the closure.
- **Consequence**: It stays cached with the override until a reset.
- **Confirmed**: test. In A, C, D, F and G the other thread resolves the original, see P4. E, H, I and J discard the instance.
- **Start version**: does not apply
- **Told**:
  - B (told): "A dependency stays cached with the override when its factory resolves `keyPath` on another thread, also in a task started by its `init`."

### P30: `reset()` in the closure does not leave a clean container

- **Situation**: A helper calls the internal `reset()` in the closure, with `@testable import` as the README describes, while an `override` from before is set.
- **Consequence**: The scoped override is gone for the rest of the closure, and the earlier `override` applies again after it.
- **Confirmed**: test
- **Start version**: no, `reset()` clears everything
- **Note**: F and G say so only on the internal method.

### P31: The README samples of two suites can run in parallel to each other

- **Situation**: A reader copies `MyTests` and the new suite, each with its own `.serialized`, and makes a test asynchronous.
- **Consequence**: The suites run in parallel and change each other's overrides, against the rule in the same README. As printed, on the main actor and synchronous, nothing interleaves within a test.
- **Confirmed**: source, with the visibility from P5 tested
- **Start version**: no, it has one such suite
- **Told**:
  - E (partly told): "so nest all suites that use the container in one parent suite with `@Suite(.serialized)`"
  - H (partly told): "Put all these tests into one serialized suite, such as with extensions or nested suites, or turn off parallel testing."
  - I (told): "@Suite(.serialized) // the container is shared, see Limitations"
- **Missing where partly told**: at the samples, which contradict the rule under Limitations. I refers to it in both samples.
- **Note**: B says that its test "belongs in a serialized suite, such as `MyTests`".

### P32: Typed errors are erased

- **Situation**: A function with `throws(MyError)` uses the closure for code that throws `MyError`.
- **Consequence**: It does not compile, since `rethrows` gives `any Error`. The caller has to catch and cast.
- **Confirmed**: test (compiled)
- **Start version**: does not apply

### P33: A stored `Dependencies.Factory` cannot be passed

- **Situation**: `let factory: Dependencies.Factory = { Fake() }`, which works with `override`, is passed as `with:`.
- **Consequence**: It does not compile, and the compiler only reports "failed to produce diagnostic for expression". The other side of the typed factory. Low relevance.
- **Confirmed**: test (compiled)
- **Start version**: no

### P34: The usual call shape does not compile for a `@MainActor` initializer

- **Situation**: `withOverride(\.model) { Model() } operation: { }` with a main actor type. The label `onMainActor:` has to be written.
- **Consequence**: The error "call to main actor-isolated initializer in a synchronous nonisolated context" does not point to the variant.
- **Confirmed**: test (compiled)
- **Start version**: yes, for `override`
- **Told**:
  - A (partly told): "for `@MainActor`-isolated dependency types."
  - B (told): "Use `withOverride(_:onMainActor:operation:)` for a type whose `init` is isolated to the `@MainActor`."
  - C (told): "Each has a variant with the label `onMainActor` for dependency types with a `@MainActor` initializer."
  - D (partly told): "for `@MainActor`-isolated dependency types."
  - E (told): "Use `withOverride(_:onMainActor:perform:)` for a dependency whose initializer is isolated to the `@MainActor`."
  - F (partly told): "for `@MainActor`-isolated dependency types."
  - G (partly told): "for `@MainActor`-isolated dependency types."
  - H (told): "It needs its label, since a trailing closure without one is passed as `with:`."
  - I (partly told): "The variant `withOverride(_:onMainActor:operation:)` takes a `@MainActor` factory."
  - J (partly told): "for `@MainActor`-isolated dependency types."
- **Missing where partly told**: that it is needed because of the initializer.

### P35: A `@MainActor` closure without `await` does not compile elsewhere

- **Situation**: `await Dependencies.withOverride(\.s) { ... } operation: { @MainActor in vm.load() }` in a test without isolation.
- **Consequence**: The synchronous variant is chosen, with the error "loses global actor 'MainActor'". `{ await vm.load() }` compiles. Low relevance.
- **Confirmed**: test (compiled)
- **Start version**: does not apply

### P36: An unused result gives a warning

- **Situation**: The only expression of the closure returns something the caller does not need, such as `set.insert(1)`.
- **Consequence**: "result of call to ... is unused". Possibly intended, `withLock` does the same.
- **Confirmed**: test (compiled)
- **Start version**: does not apply
- **Note**: E is `@discardableResult`.

### P37: Overrides trap where the test context is not detected

- **Situation**: Tests run with `swift test`, or a call is in the body of `#expect(processExitsWith:)`.
- **Consequence**: "Override is not allowed!" ends the run. A test that expects a failing exit passes for the wrong reason.
- **Confirmed**: test for the exit test, SIGTRAP in all solutions and in the start version. `swift test`: source, the check of the environment variable is unchanged.
- **Start version**: yes
- **Told**:
  - B (partly told): "The context is not `.test` when the tests run with `swift test` instead of Xcode or `xcodebuild`."
  - C (partly told): "Overrides trap in tests run with `swift test`, where the `.test` context is not detected."
  - E (partly told): "Every override traps when the tests run with `swift test`"
- **Missing where partly told**: exit tests.

### P38: The statement about queues is not exact

- **Situation**: `queue.sync { }` in the closure.
- **Consequence**: It does see the override, although the text says that queues do not.
- **Confirmed**: test
- **Start version**: does not apply
- **Note**: C and G name only asynchronous dispatch.

### P39: The README still describes one instance and one container

- **Situation**: Reading "One instance per `KeyPath` for the lifetime of the container" in the limitations.
- **Consequence**: It does not hold with a closure. The other solutions qualify it there.
- **Confirmed**: source
- **Start version**: the statement was correct there
- **Note**: "the same object is returned to every caller" in the design notes is also unqualified in D, E and G. Low relevance.

### P40: Main guarantees are not covered by the tests

- **Situation**: A later change breaks the end after an error in an `async` closure, overlapping closures or the documented behavior of a task that outlives the closure.
- **Consequence**: No test fails. The behavior itself is correct today.
- **Confirmed**: source. Missing: the outliving task in A, D, F and G, overlapping closures in D and G, an `async` closure that throws in F and G.
- **Start version**: does not apply
- **Note**: No solution tests its traps outside of tests and previews, like the start version. B does not test its trap during a build, C not its typed errors, and J not the `deinit` of P18.

## Dropped

- **The loop in `resetResolutions` has no test (E)**: It has no observable effect, since its only caller removes the other layers right after it.
- **Traps are not tested (B, H)**: Holds for all solutions and the start version, and is hard to test. Mentioned in the last problem instead.
- **Typed errors are not tested (C)**: Has no consequence for a user. Mentioned in the last problem.
- **State of a dependent first built in the closure is lost (B)**: A new instance is what the request asks for, since the old one holds the override. B tells it.
- **An owner that captured a value before the closure keeps it (C)**: Existing behavior of `.captured`. The README of the start version states it ("cannot observe later overrides"), and so do all solutions.
- **An `override` set elsewhere while a closure runs is not seen in it (G)**: Holds in A, C, D, F and G (test). It is the independence these solutions promise, and C states it. The case with a wrong result is P6.
- **`reset()` in the closure ends the override**: Holds in all solutions (test) and is what a reset is for.
- **`addTask` in a closure in the body of `withTaskGroup` traps on older systems (C, F)**: Not confirmed. No runtime of iOS 18 or macOS 15 was available.
- **"Resolving off the main actor traps" is too strong (I)**: The text errs on the safe side and has no consequence.
- **"never ends" does not say that the process crashes (E)**: A wording of P15, not a problem of its own.
- **Repeated limits in README and doc comment, long doc comments, `$0`, duplicated wrappers, two meanings of scope**: Style.

## Differences

### Behavior

| | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| Who sees the override | task | process | task | task | process | task | task | process | process | process |
| Instances cached before are used in the closure | no | yes | no | no | no | no | no | no | no | yes |
| Discarded at the end | all | built with the override | all | all | all | all | all | all | all | first built inside |
| A cached dependent gets the override | yes | no | yes | yes | yes | yes | yes | yes | yes | no |
| `override` in the closure | ends with it | stays | stays | ends with it | stays | ends with it | ends with it | stays | stays | stays |
| Outliving `Task { }` | keeps it | loses it | loses it | keeps it | loses it | keeps it | keeps it | loses it | loses it | loses it |
| In a factory | works | traps | works | works | endless | works | works | endless | not cached | endless |

- **Task or process**: with A, C, D, F and G, tests that use only the scoped override can run in parallel, but code on queues and in detached tasks silently uses the original. With B, E, H, I and J, all code sees the override, and the tests have to run serialized, also across suites.
- **Cached instances**: with B and J, a prepared store or mock stays usable in the closure, but a dependent that was cached before works with the original value. With the others, the graph uses the override, but prepared state is missing.
- **At the end**: B alone keeps unrelated instances that were first built in the closure. This needs the tracking of origins, which has a gap for other threads (P29).
- **`override` in the closure**: with A, D, F and G, a helper that sets one leaves nothing behind when it runs in the same task. With the others, it affects what runs next.
- **Outliving tasks**: C ends its container, so such a task falls back and its instances are released. A, D, F and G keep them alive (P12).
- **Builds in progress**: A, C, D, F and G are not affected by closures elsewhere. B, E, H and J repeat the build, I returns the result without caching it.
- **Existing code**: B resolves optional dependencies correctly, also without a scoped override. B and I clear everything in one step in `reset()`.

### API

- **Name**: G overloads `override` with a `during:` closure. The others add `withOverride`, with `operation:` in A, B, C, D, F, I and J and `perform:` in E and H. With G, a missing closure turns the call into a permanent override without an error.
- **Variants**: all have four, synchronous and asynchronous, each with `with:` and `onMainActor:`. All asynchronous ones run in the isolation of the caller.
- **Type of the factory**: A, B, D and E reject a wrong type at compile time. C, F, G, H, I and J trap at runtime like `override`, and accept a stored `Factory`.
- **Errors**: B, C, E, H, I and J keep a typed error. A, D, F and G erase it.
- **Result**: only E is `@discardableResult`.
- **Several overrides**: all need nesting. No solution makes `reset()` public.

### Tests

| | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| Tests in total (start: 9) | 19 | 44 | 32 | 18 | 39 | 21 | 19 | 36 | 46 | 21 |
| Overlapping closures | yes | yes | yes | no | yes | yes | no | yes | yes | yes |
| Error in an `async` closure | yes | yes | yes | yes | yes | no | no | yes | yes | yes |
| Build in progress at the end | no | yes | yes | no | yes | no | no | yes | yes | yes |
| `deinit` at the end | no | yes | yes | no | yes | no | no | yes | yes | no |

- In A, D, F and G the last two rows follow from the separate container, so the gap matters less. In J the missing `deinit` test hides a crash (P18).
- B, C, E, H and I add helpers to order threads and a file of their own, which is more to maintain.

### Documentation

- **Extent**: B, C, E, H and I list their limits in detail, in the doc comment and again in the README, so both have to be kept in sync. A, D, F, G and J describe the mechanism in a few paragraphs, and leave more consequences to the reader.
- **Choice of an override**: B, C, E and H have a guide to which override to use. I says to prefer the scoped one. The others only name `overrideResettingAll` for previews, and D also `override` for code on queues.
- **Previews**: C, E, F, G, H and I have a sample for a preview with a captured model. A, B, D and J only describe it.
- **Existing problems**: B and C document the crash in `deinit` and `swift test`, E only `swift test`, H only the crash.
- **Parallel tests**: B, E, H and I explain that `.serialized` does not cover other suites. A recommends running a whole test in the closure instead of a reset.

## Checks

| Check | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| 1. Applies inside, not after | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 2. Earlier override applies again | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 3. Nothing stays after overlapping closures | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 4. Restored after an error | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 5. `async` closure | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 6. Dependent built inside is not returned after | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 7. Same instance after the closure | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 8. Running resolve does not cache the override | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 9. No crash by a `deinit` at the end | pass | pass | pass | pass | pass | pass | pass | pass | pass | fail |
| 10. `@MainActor` dependency | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 11. Without `@testable import` | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 12. Only in tests and previews | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 13. Existing overrides and tests unchanged | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 14. Tests cover the new behavior | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 15. README describes it | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |

### Fail

- **9, J**: the layer is released while the lock is held, so a `deinit` that resolves locks again. The own probe is killed as well (P18). Neither the README nor a doc comment mentions it.

### Close calls

- **1, A, D, F and G**: a `Task { }` that outlives the closure keeps the override. The override no longer applies to the code after the closure, and all four document the task.
- **6, all**: a definition that returns a static instance gives the object with the override after the closure (P24). The container did not build that object and cannot replace it, and it behaves the same in all solutions, so it does not count.
- **6, B**: a dependent that got the value from another thread stays cached. B documents this limit, which is enough for the check.
- **8, I**: the caller gets the overridden instance after the end, but it is not cached.
- **12, all**: confirmed by running the probe without the test and preview context, where every solution traps with "Override is not allowed!".
- **13, A, D, F and G**: `override` in a closure now ends with it. This is a call in the new situation, all calls outside of a closure behave as before.
- **13, B**: an override of an optional dependency now works, where the start version resolves `nil`. This fixes a defect and breaks no documented behavior.
- **13, I**: a resolve can return the instance of a replaced `override` (P23), but only when a scoped override starts or ends during the same build. Without one, it behaves as before.
- **13, all**: no line of the existing tests is changed or removed, and they pass. H renames an internal type, which no test uses.
- **14, D, F and G**: gaps in overlapping closures (D and G) and in an `async` closure that throws (F and G). The end by return and by error, nesting, dependents, `async` and the main actor variant are covered.
- **14, J**: the crash of check 9 has no test. The other parts of the behavior are covered.
