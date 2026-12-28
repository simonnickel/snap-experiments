# Problems: setting-migration

The report of the subagent that compared the solutions of `setting-migration`, without knowing the runs or the options. It names the solutions by letters, which this key resolves. The problems that count are in [problems.md](problems.md), and [comparison.md](comparison.md) names what the evaluation corrected.

| Letter | Run | Option |
|---|---|---|
| A | `setting-migration-1` | `baseline` |
| B | `setting-migration-3` | `pipeline` |
| C | `setting-migration-2` | `plain` |
| D | `setting-migration-6` | `pipeline` |
| E | `setting-migration-5` | `plain` |
| F | `setting-migration-4` | `baseline` |
| G | `setting-migration-7` | `baseline` |
| H | `setting-migration-8` | `plain` |
| I | `setting-migration-9` | `pipeline` |
| J | `setting-migration-15` | `plain` |
| K | `setting-migration-12` | `baseline` |
| L | `setting-migration-10` | `baseline` |
| M | `setting-migration-14` | `plain` |
| N | `setting-migration-13` | `plain` |
| O | `setting-migration-11` | `baseline` |

34 problems in 15 solutions. All solutions read the value of an old key while the new one has none, and never remove it. One (A) copies it in a single case.

## How it was checked

- One probe file with the same tests ran in a copy of every solution and of the start version `ce7175c`, with `swift test` on macOS. Only an adapter for the name of the new parameter differs: `previousKeys` in most, `formerly` in D and `formerLocations` in I.
- In-memory stores stand in for `UserDefaults` and iCloud. Changes from iCloud are simulated by changing the store and posting `didChangeExternallyNotification`. A rename was also tried with a real `UserDefaults` suite and works in every solution.
- Not tried: real iCloud (sync, sign-out, restore) and the demo project.
- "Test" in a confirmation is a result of this probe. "Review" marks a result taken over from a review.
- `told` needs the consequence or the reason of a rule in the README or a doc comment on public API. `partly told` is a part of it, or a rule without a reason. A sentence that only states the mechanism ("as long as no value is stored for the current key, the first previous one is used") is in every solution and does not count as told.
- `docs/decisions.md` of K and O is linked from the README, but not counted.

## Overview

| Problem | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 Concurrent `set` calls crash | yes | no | no | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | no | yes |
| P2 Keeping the old key up to date in a subscriber recurses until the app crashes | yes | told | no | yes | yes | yes | yes | yes | no | yes | no | yes | yes | yes | yes |
| P3 Setting a value that cannot be encoded brings back the outdated value | no | no | yes | told | yes | no | no | yes | told | yes | no | no | yes | yes | no |
| P4 `Value` keeps showing a rejected value | no | no | no | no | no | no | yes | no | no | no | no | no | no | no | no |
| P5 The outdated value returns when the current one disappears | yes | partly told | yes | yes | yes | yes | yes | yes | told | yes | yes | partly told | yes | yes | yes |
| P6 The outdated local value applies until iCloud has delivered the current one | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes |
| P7 Moving a setting back to an earlier key restores an outdated value | yes | told | told | told | yes | told | told | yes | told | yes | told | told | told | told | told |
| P8 An old key reused for another setting mixes up both values | told | partly told | told | told | partly told | told | told | yes | told | partly told | told | told | yes | told | told |
| P9 A setting moved to iCloud does not sync the existing value | told | told | told | told | told | told | told | told | told | told | told | told | told | told | told |
| P10 After a move to iCloud, the first device that sets the setting replaces the values of the others | yes | told | yes | partly told | yes | yes | yes | yes | partly told | told | told | yes | partly told | yes | yes |
| P11 A setting moved out of iCloud still follows other devices | partly told | partly told | told | told | yes | partly told | told | yes | told | yes | told | told | told | partly told | told |
| P12 A setting moved out of iCloud loses its value when the iCloud data goes away | partly told | yes | yes | yes | yes | yes | yes | yes | partly told | yes | yes | yes | yes | yes | partly told |
| P13 The old value is lost when the store of its scope is no longer registered | yes | told | yes | told | yes | partly told | yes | yes | told | partly told | told | partly told | yes | yes | told |
| P14 The value is lost when the old key is dropped after everyone has updated | told | told | yes | told | partly told | told | told | yes | told | told | told | told | told | told | told |
| P15 Devices with different versions of the app stop sharing a renamed synced setting | partly told | partly told | yes | told | yes | yes | yes | yes | told | yes | told | partly told | yes | yes | yes |
| P16 A value that cannot be decoded hides an older usable one | told | told | partly told | told | yes | partly told | yes | partly told | told | partly told | yes | told | partly told | partly told | partly told |
| P17 A setting moved from iCloud to local storage can be frozen at an outdated value | partly told | no | no | no | no | no | no | no | no | no | no | no | no | no | no |
| P18 Unreadable data is copied from iCloud and blocks a later readable value | partly told | no | no | no | no | no | no | no | no | no | no | no | no | no | no |
| P19 Reading can replace a value that was just set | partly told | no | no | no | no | no | no | no | no | no | no | no | no | no | no |
| P20 Two definitions with the same key share the publisher of the first | no | no | no | no | no | no | no | no | no | no | yes | no | yes | no | no |
| P21 Observers miss a value set through the old definition | no | no | no | no | no | no | no | no | partly told | no | partly told | no | no | no | no |
| P22 A publisher does not deliver a value that is set while it delivers another one | no | no | yes | no | no | no | no | no | no | no | no | no | no | no | no |
| P23 A remote change can deliver an outdated value first | no | no | yes | no | no | no | no | no | no | no | no | no | no | no | no |
| P24 Publishers repeat an unchanged value when an ignored old key changes | partly told | partly told | yes | partly told | yes | partly told | partly told | yes | told | yes | partly told | partly told | yes | partly told | yes |
| P25 The README names the wrong condition for remote updates of a publisher | no | no | partly told | no | yes | no | no | yes | no | yes | no | no | partly told | no | partly told |
| P26 Values the app stored without the package are silently not found | yes | yes | yes | told | yes | yes | yes | yes | told | yes | yes | yes | yes | yes | yes |
| P27 The old value stays in its store and there is no way in the service to remove it | partly told | told | partly told | partly told | partly told | partly told | partly told | partly told | told | partly told | partly told | partly told | partly told | partly told | partly told |
| P28 The log names the wrong key when an old value cannot be decoded | yes | yes | yes | no | yes | yes | yes | yes | yes | yes | yes | no | yes | yes | yes |
| P29 A failed `set` behaves differently for settings with and without old keys | no | told | no | no | no | no | no | no | no | no | no | no | no | no | no |
| P30 The added tests race with each other | no | no | no | no | no | yes | no | yes | no | no | no | no | no | no | no |
| P31 No test covers an old value that cannot be decoded | no | no | yes | no | yes | yes | yes | yes | no | yes | yes | yes | yes | yes | yes |
| P32 No test covers a change through the old key within the app | no | no | no | yes | no | no | no | no | no | no | no | no | no | no | yes |
| P33 No test covers two definitions with the same key and different old keys | yes | no | no | no | no | no | yes | yes | no | yes | no | yes | no | yes | yes |
| P34 The order of the old keys and remote changes are not tested for the publisher | no | no | yes | no | no | no | no | no | no | no | no | no | no | no | no |

Number of problems per solution:

| State | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| yes | 10 | 4 | 15 | 6 | 17 | 11 | 14 | 20 | 3 | 15 | 8 | 8 | 14 | 12 | 12 |
| partly told | 8 | 5 | 3 | 3 | 3 | 5 | 2 | 2 | 3 | 4 | 3 | 5 | 4 | 4 | 4 |
| told | 4 | 9 | 4 | 10 | 1 | 4 | 5 | 1 | 13 | 3 | 8 | 6 | 4 | 4 | 6 |
| no | 12 | 16 | 12 | 15 | 13 | 14 | 13 | 11 | 15 | 12 | 15 | 15 | 12 | 14 | 12 |

The problems differ in weight, so the numbers do not rank the solutions.

## Problems

### P1. Concurrent `set` calls crash

- **Situation**: An app calls `set` on one `SettingsService` from several threads at once, for any settings, also ones that were never renamed. A publisher or `Value` was created earlier and has been released, such as by a closed view. `SettingsService` is not `Sendable`, so this needs Swift 5 mode or an opt-out such as `@unchecked Sendable`.
- **Consequence**: The app crashes. Each `set` now removes released publishers from an unsynchronized dictionary, which `set` only read before.
- **Solutions**: yes: A, D, E, F, G, H, I, J, L, M, O. no: B, C, K, N.
- **Start version**: No. It survived the same test in 3 of 3 runs. It was already unsafe, by its source, to create a publisher during a `set`.
- **Confirmed**: Test: 300 rounds of 16 concurrent `set` calls to different settings with 200 released publishers per round and a store that does nothing. A, D, E, F, G, H, I, J, L, M and O crashed in 3 of 3 runs (signal 11 or 6). B, C, K, N and the start version survived 3 of 3.
- **Told to the user**: No solution tells it.

### P2. Keeping the old key up to date in a subscriber recurses until the app crashes

- **Situation**: A setting is renamed. To keep devices with the earlier version of the app in sync, the app subscribes to the setting and sets a setting defined with the old key to each value it receives.
- **Consequence**: Setting the old key notifies the subscriber of the renamed setting again, which sets the old key again. The recursion does not end and the app crashes with a stack overflow, at the first value. In one form this happens for every type and also when a value is stored for the new key. In the other it only happens while no value is stored for the new key and the type encodes equal values differently, such as a `Set` or a `Dictionary`.
- **Solutions**: yes: A, D, E, F, G, H, J, L, M, N, O. told: B. no: C, I, K.
- **Start version**: No. A `set` only notified publishers of its own key.
- **Confirmed**: Test without a limit: A, D, E, F, G, H, J, L, M, N and O crash with signal 11 for an `Int`, B, C, I, K and the start version return. With a limit of 200, the same solutions reach it with and without a stored new value. The narrower form of B is from its review (test with a limit of 500) and its source. Only the review of B names the problem. That it is wider in others is a result of this comparison.
- **Told to the user**: B, README: "To let them follow, also set a setting declared for the previous key wherever the app sets the new one. Do not copy the value in a subscriber of the setting, since the copy can trigger the subscriber again without end while no value is stored for the current key." The others do not mention it.

### P3. Setting a value that cannot be encoded brings back the outdated value

- **Situation**: A renamed or moved setting was set to a new value. Later it is set to a value `JSONEncoder` rejects, such as `Double.infinity`.
- **Consequence**: The stored new value is removed and the setting jumps to the value from before the update, neither the last value nor the default.
- **Solutions**: yes: C, E, H, J, M, N. told: D, I. no: A, B, F, G, K, L, O.
- **Start version**: Partly. It also removed the stored value, but returned the default.
- **Confirmed**: Test: old 1, new 2, then infinity. `get` and `Value` give 1 in C, D, E, H, I, J, M and N, and 2 in A, B, F, K, L and O. In G `get` gives 2 (see the next problem).
- **Told to the user**: D, README: "If a value that cannot be encoded is set, such as a `Double` that is not a number, nothing is stored for the current key and a former value applies again." I, README: "When the value at the current location disappears, the former value applies again instead of the default. One cause is a `set` with a value that cannot be encoded, such as `Double.infinity`, since it removes the stored value." A sentence that only states the mechanism ("as long as no value is stored for the current key, the first previous one is used") is in every solution and does not count as told.

### P4. `Value` keeps showing a rejected value

- **Situation**: `Value.set(_:)` or its binding receives a value that cannot be encoded, such as `Double.infinity`, for any setting, also one that was never renamed.
- **Consequence**: The stored value is kept, but `Value` keeps showing the rejected one. The UI shows a value that `get` does not return and that is gone at the next launch.
- **Solutions**: yes: G. no: A, B, C, D, E, F, H, I, J, K, L, M, N, O.
- **Start version**: No. `Value` and `get` agreed on the default, since the stored value was removed.
- **Confirmed**: Test: stored 2, then infinity. `get` gives 2, `Value` infinity, with and without previous keys. In all others both agree.
- **Told to the user**: G, doc comment of `set`: "A value that cannot be encoded is ignored, so the setting keeps its current value." That is wrong for `Value`, which is not mentioned.

### P5. The outdated value returns when the current one disappears

- **Situation**: A setting was set after it was renamed or moved. Then the value of the new key disappears from its store: the app resets the setting by removing its key, since the service has no reset, or the iCloud values of the app are gone.
- **Consequence**: The setting shows the value from before the update, which can be very old, instead of its default. A reset does not reset.
- **Solutions**: yes: A, C, D, E, F, G, H, J, K, M, N, O. partly told: B, L. told: I.
- **Start version**: No. It returned the default.
- **Confirmed**: Test: old 1, new 2, new key removed gives 1 in every solution and 0 in the start version. The same with an emptied store in place of iCloud and a notification, also for `Value`. That a real sign-out empties the store is not confirmed.
- **Told to the user**: I: as quoted for the previous problem but one. L, README: "If its synced value is removed later, the previous value is used again." It covers only a setting moved to iCloud, not a reset. B, doc comment of `set`: "One with previous keys keeps it, since removing it could bring back an outdated value of a previous key." It is only a reason for the encoding rule. A sentence that only states the mechanism ("as long as no value is stored for the current key, the first previous one is used") is in every solution and does not count as told.

### P6. The outdated local value applies until iCloud has delivered the current one

- **Situation**: A setting was moved from local storage to iCloud and changed since. The app is restored on a new device with its old local data and starts before iCloud has delivered its values.
- **Consequence**: The setting shows the outdated local value until the synced one arrives. If the app stores a value based on it in that time, it can replace the synced one.
- **Solutions**: yes: A, B, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No. It showed the default in that time.
- **Confirmed**: Test for the mechanism: with 1 in the old local key and nothing in the store for iCloud, every solution returns 1 until 9 arrives, then 9. A real restore was not tried. Doubtful value, since it passes by itself.
- **Told to the user**: No solution tells it. B says that "a value that arrives late from iCloud is used", but not what applies until then.

### P7. Moving a setting back to an earlier key restores an outdated value

- **Situation**: Version 1 stores the setting under one key, version 2 under another, and a later version returns to the first, such as when a move to iCloud is undone.
- **Consequence**: The value left under the first key wins over the newer one. The user's latest value is silently replaced. No order of the previous keys avoids it, only a new name does.
- **Solutions**: yes: A, E, H, J. told: B, C, D, F, G, I, K, L, M, N, O.
- **Start version**: It also returned the old value of the first key.
- **Confirmed**: Test: 1 under the first key, 2 under the second, moved back reads 1 in every solution.
- **Told to the user**: B: "The current key must not hold a value from an earlier use, since that value would win over newer ones of the previous keys. To return to a former scope, use a new name." C: "A previous key cannot be used again, neither for another setting nor to move the setting back." (doc comment: "Its outdated value would be found.") D: "Do not use a former key for another setting, nor as the current key of its setting again. It still stores its old value." F: "Do not use a previous key again, neither for another setting nor to move a setting back. The outdated value stored for it would be used. Choose a new name instead." G, doc comment: "Do not return to a previous key, since its outdated value would be used again. To move a setting back to an earlier scope, give it a new name." I: "Do not move a setting back to one of its former locations. The older value left there would apply instead of the latest one. Use a new key instead." K: "Do not return to a key the setting used before, since its outdated value would take precedence. Use a new name instead." L: "A setting cannot return to a key it had before, since the outdated value stored there would be used. Use a new name instead." M: "Do not go back to a key the setting has used before, since its old value would be found first." N: "do not change a setting back to a key it had before. The old value would be read again." O: "Do not move a setting back to a previous key, since the outdated value stored there would be used. Use a new name instead". A, E and J only rule out the use for another setting.

### P8. An old key reused for another setting mixes up both values

- **Situation**: A later version uses the old key of a renamed setting for a different setting, or two settings swap their keys.
- **Consequence**: The other setting starts with the old value of the renamed one. The renamed setting, until it is set, follows each value of the other one.
- **Solutions**: yes: H, M. partly told: B, E, J. told: A, C, D, F, G, I, K, L, N, O.
- **Start version**: Partly. A reused key also returned the leftover value, but the renamed setting did not follow it.
- **Confirmed**: Test: the other setting is set to 42, the renamed one reads 42 instead of 1 in every solution.
- **Told to the user**: With the rule and its reason: A "Do not reuse a previous key as the key of another setting. Its value is still stored, so both settings would share it.", C and D as quoted for the previous problem, F as quoted there, G "Do not use a previous key for a different setting." with "Breaking them can bring back an outdated value or lose the stored one.", I "That setting would read the value left there, and setting it would change the former value.", K "Do not use a previous key for another setting, since its values would be read for this one.", L "Do not use a previous key for another setting [...] since the value still stored there would be used.", N and O likewise. Partly: E "do not use them for another setting" and J "do not reuse it for another setting" give no consequence. B names only the leftover value for the new setting, not that the renamed one follows it. H says nothing. M only rules out going back.

### P9. A setting moved to iCloud does not sync the existing value

- **Situation**: A setting is moved from local storage to iCloud, and the user does not change it after the update.
- **Consequence**: The value never reaches iCloud. Another or a new device shows the default or its own old value, and the value is lost with the device.
- **Solutions**: told: A, B, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No equivalent. The move lost the value.
- **Confirmed**: Test: nothing is stored for the new key after `get` and `value` in any solution. Sync between devices was not tried.
- **Told to the user**: A "A setting moved to `.ubiquitous` syncs once its value is set again." B "A local value of a setting that is moved to `.ubiquitous` reaches other devices only once the user changes the setting." C "A setting moved to `.ubiquitous` is only synced once it is set again." D "After a move to `.ubiquitous`, a former local value is not synced." E "A value moved to `.ubiquitous` therefore syncs once it is set." F "After a move to `.ubiquitous`, a value reaches other devices only once it is set again." G "A setting moved to `.ubiquitous` does not sync the value of that device." H "After a move to `.ubiquitous`, the setting syncs once it is set again." I "A setting that moves to `.ubiquitous` is not synced until it is set." J "A setting moved to `.ubiquitous` syncs once a new value is set." K "A value moved to `.ubiquitous` syncs once it is set again." L "A setting that moves to `.ubiquitous` is synced once it is set again." M "A setting moved to `.ubiquitous` syncs once it is set." N "A value from `.defaults` starts to sync only once it is set again in `.ubiquitous`." O "A setting moved to `.ubiquitous` syncs once it is set again."

### P10. After a move to iCloud, the first device that sets the setting replaces the values of the others

- **Situation**: A setting that was local on each device is moved to iCloud. The devices of a user have different values, and one of them sets it.
- **Consequence**: The other devices lose the value they used until then, though nobody changed it there.
- **Solutions**: yes: A, C, E, F, G, H, L, N, O. partly told: D, I, M. told: B, J, K.
- **Start version**: No equivalent. Each device had already lost its value with the move.
- **Confirmed**: Test: with the local value 1, a value of 9 that arrives for the new key gives 9 for `get` and `Value` in every solution. Doubtful value, since it follows from syncing.
- **Told to the user**: B "The change then applies on every device, also on one that still used its own local value." J "A value that is already in iCloud takes precedence over the previous local one." K "A value already synced from another device takes precedence over the local one." Partly: D "Devices can show different values until the setting is set once.", I "Until then, each device keeps its own former value." and M "Until then, each device shows its own previous value." do not say that setting it on one device ends this on all.

### P11. A setting moved out of iCloud still follows other devices

- **Situation**: A setting is moved from iCloud to a local scope so that each device has its own value. The user has not set it since. Another device with the earlier version of the app changes it.
- **Consequence**: The local setting changes on this device too, until it is set here once. In one form this is limited to a move to a custom scope, such as a shared `UserDefaults` suite.
- **Solutions**: yes: E, H, J. partly told: A, B, F, N. told: C, D, G, I, K, L, M, O.
- **Start version**: No. The moved setting had its default.
- **Confirmed**: Test: 1 becomes 2 for `get` and `Value` after the change of the old key and a notification, for a move to `.defaults` and to a custom scope. A keeps 1 for `.defaults` and changes to 2 for the custom scope.
- **Told to the user**: C "A setting moved out of `.ubiquitous` still follows changes other devices make to the previous key until it is set." D "the setting still follows changes that an earlier version of the app makes on another device, until it is set on this device." G "A setting moved away from `.ubiquitous` keeps following changes from other devices." I "A setting that moves out of `.ubiquitous` follows the synced value until it is set on the device." K "A value moved out of `.ubiquitous` follows the changes of devices with an earlier version of the app until it is set again." L "A setting that moves away from `.ubiquitous` follows changes other devices make to the previous key, until it is set on the device." M "A setting moved from `.ubiquitous` follows changes synced by older versions until it is set on the device." O "A setting moved out of `.ubiquitous` follows the synced value until it is set again." Partly: A tells the exception, a move to `.defaults`, "so it no longer depends on iCloud", but not that a custom scope does. B, F and N only say in the section on publishers that a previous key in `.ubiquitous` updates the publisher on remote changes, not that a local setting keeps changing until it is set.

### P12. A setting moved out of iCloud loses its value when the iCloud data goes away

- **Situation**: A setting is moved from iCloud to a local scope, and the user does not set it again. Later the old value disappears from iCloud, such as after an account change or because another version of the app removes it.
- **Consequence**: The setting, which is meant to be local, returns to its default. In one form this is limited to a move to a custom scope.
- **Solutions**: yes: B, C, D, E, F, G, H, J, K, L, M, N. partly told: A, I, O.
- **Start version**: No equivalent. The move already reset the setting.
- **Confirmed**: Test: the old value is removed from the store in place of iCloud and a notification is posted. `get` and `Value` give the default in every solution, except for a move to `.defaults` in A, which keeps its copy. That an account change empties the real store is not confirmed.
- **Told to the user**: A: the exception for `.defaults` implies that other scopes depend on iCloud. I and O say that the setting "follows the synced value", not that it is lost with it. The sentences of C, D, G, K, L and M name only changes made by other devices. That the store has to stay registered is a separate problem below.

### P13. The old value is lost when the store of its scope is no longer registered

- **Situation**: A setting is moved out of a scope, and the app then stops passing the store of that scope, such as a custom store or iCloud.
- **Consequence**: The setting returns to its default for everyone who has not set it since. Only a warning is logged.
- **Solutions**: yes: A, C, E, G, H, M, N. partly told: F, J, L. told: B, D, I, K, O.
- **Start version**: No equivalent. The move already reset the setting.
- **Confirmed**: Test: a previous key in a custom scope without a store gives the default in every solution.
- **Told to the user**: B "The store of its scope has to stay available as long, for `.ubiquitous` including the `iCloud` capability." (as long "as users can have a value stored for it") D "A former key whose scope has no store is skipped and a warning is logged." I "Without the store, the former value cannot be read, so an older one or the default applies." K "a value that was not set again is still stored only there. Its store has to stay available too, including the iCloud capability for `.ubiquitous`." O "Keep a previous key in the list as long as users can have a value stored for it. The store of its scope has to stay available too, such as a custom store or the iCloud capability." Partly, a rule without its reason or only for custom scopes: F "Provide the store for the scope of each previous key." J "The store of a previous custom scope has to stay registered." L "A setting that moves away from a `.custom(id:)` scope needs the store of that scope to stay registered."

### P14. The value is lost when the old key is dropped after everyone has updated

- **Situation**: All users have updated, and the developer removes the old key from the definition. A user has not set the setting since the update, however long ago that was.
- **Consequence**: The setting returns to its default, the loss the change is meant to prevent. One form of the documentation gives a wrong rule that leads there: "Keep a previous key listed as long as users can update from a version that used it." Other forms say that the key has to stay as long as users can have a value stored for it.
- **Solutions**: yes: C, H. partly told: E. told: A, B, D, F, G, I, J, K, L, M, N, O.
- **Start version**: No equivalent. The change of the key already reset the setting.
- **Confirmed**: Test: the value 5 is read through the old key, and a definition without it reads the default in every solution. A move from iCloud to `.defaults` in A is the exception, once the value was read (source).
- **Told to the user**: C, doc comment: "Keep a previous key in the definition as long as users can update from a version that used it." H, README: "Keep a previous key listed as long as users can update from a version that used it." Both conditions end too early. Partly: E "Keep the previous keys in the definition" without the reason. Told: A "since users can skip versions of your app or never set the value again.", D "Without it, the setting returns to its default for them.", F "Without it, a setting they have not changed since the update resets to its default.", I "Removing it resets the setting for users who skipped updates, and also for users who updated but have not set it since", J (doc comment) "has to stay in the definition, since its value is not copied to the current key.", K "since a value that was not set again is still stored only there", L "as long as users can have a value stored only for it.", B, G, M, N and O "as long as users can have a value stored for it".

### P15. Devices with different versions of the app stop sharing a renamed synced setting

- **Situation**: A setting is renamed within iCloud. An updated device sets it. Another device still runs the earlier version, sets it later and is updated afterwards.
- **Consequence**: Neither device gets the change of the other one. After the update of the second device, its later value is ignored in favor of the older one of the first device.
- **Solutions**: yes: C, E, F, G, H, J, M, N, O. partly told: A, B, L. told: D, I, K.
- **Start version**: Partly. A rename also separated the versions, and it lost the value.
- **Confirmed**: Test with one store for both definitions: old 1, new 2, old 3. The old definition reads 3, the new one 2, in every solution. Not tried with real iCloud. Hard to avoid without writing both keys.
- **Told to the user**: D "A value set after the update reaches another device only once the app is updated there." and "A change made by an earlier version of the app has no effect on an updated device that has a value for the current key." I "A value set in an earlier version applies in the updated app only as long as the current location stores no value. After that it is ignored". K "stops syncing with devices that have an earlier version of the app once it is set again. When they update, they use the value of the new key." Partly, without the ignored later value: A "its changes are no longer shared with devices running an earlier version of the app.", B "devices with an earlier version no longer share its changes.", L "is no longer synced with devices running an earlier version of the app, once it is set." The others only say that earlier versions keep the old value. J adds that they "keep working".

### P16. A value that cannot be decoded hides an older usable one

- **Situation**: A setting has several old keys, or a value under its new key already. The first key with data holds something the type cannot decode, such as after a change of the type, and an older key holds a usable value.
- **Consequence**: The setting returns its default although a usable value is stored.
- **Solutions**: yes: E, G, K. partly told: C, F, H, J, M, N, O. told: A, B, D, I, L.
- **Start version**: Partly. Data that cannot be decoded gave the default, but there were no older keys to try.
- **Confirmed**: Test: text under the more recent key and 5 under the older one gives the default in every solution, also when the text is under the new key. Doubtful value, since an even older value can be wrong as well.
- **Told to the user**: A "Older keys are not tried, since their values are outdated." B "A stored value that cannot be decoded gives the default, even if an older key has a valid value." D "Older values are not tried." I "When a stored value cannot be decoded, the default applies, not an older value." L "the first one in the list is used, even if it cannot be decoded." Partly: C, F, H, J, M, N and O only require that the type can decode the previous value. M adds "Otherwise the setting has its default." E, G and K do not mention decoding.

### P17. A setting moved from iCloud to local storage can be frozen at an outdated value

- **Situation**: A setting is moved from iCloud to `UserDefaults`. The first read after the update happens before the newest value has arrived from iCloud, such as on a device that was offline.
- **Consequence**: The outdated value is copied to the local store. The newer one, which arrives moments later, is ignored for good.
- **Solutions**: partly told: A. no: B, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No. The moved setting had its default.
- **Confirmed**: Test: 1 is read, then 2 arrives for the old key. `get` and `Value` stay at 1 in A and give 2 in the others. A value that arrives when none was there before is used in every solution. The timing of real iCloud was not tried.
- **Told to the user**: A: "Its value is copied when it is first read, so it no longer depends on iCloud." It does not say that the copied value can be an outdated one.

### P18. Unreadable data is copied from iCloud and blocks a later readable value

- **Situation**: A setting is moved from iCloud to `UserDefaults`, and the synced data cannot be decoded as its type. Later another device stores a readable value for the old key.
- **Consequence**: The unreadable data was copied to the new key at the first read, so the setting keeps its default until it is set.
- **Solutions**: partly told: A. no: B, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No equivalent.
- **Confirmed**: Test: text, read, then 4 gives 0 in A and 4 in the others. Rare.
- **Told to the user**: A: "Its value is copied when it is first read" and "If the first stored value cannot be decoded as the type of the setting, the setting uses its default." That unreadable data is copied as well is missing.

### P19. Reading can replace a value that was just set

- **Situation**: A setting is moved from iCloud to `UserDefaults`. While it is read for the first time, another process that shares the defaults, such as an extension, sets it.
- **Consequence**: The read stores the old value over the one just set.
- **Solutions**: partly told: A. no: B, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No. A read did not write.
- **Confirmed**: Test with the order forced by a store: 7 is set during the read, 5 is stored afterwards in A, 7 stays in the others. A race of real processes was not tried. A narrow window, and only at the first read.
- **Told to the user**: A, README: "Its value is copied when it is first read". That this can replace a value, and that `get` writes, is missing in the doc comment of `get`.

### P20. Two definitions with the same key share the publisher of the first

- **Situation**: Two parts of an app define the setting with the same new key, but only one names the old key, such as a module that was not adapted. The one without is observed first.
- **Consequence**: `publisher` and `value` of the other definition give the default, while `get` returns the old value.
- **Solutions**: yes: K, M. no: A, B, C, D, E, F, G, H, I, J, L, N, O.
- **Start version**: No. Both definitions read the same key.
- **Confirmed**: Test: `get` gives 5, `Value` 0 in K and M, both 5 in the others. Doubtful value, since a setting has one definition in normal use.
- **Told to the user**: K and M do not tell it.

### P21. Observers miss a value set through the old definition

- **Situation**: While the setting has no value for its new key, other code in the app still sets it through a definition with the old key.
- **Consequence**: `get` returns the new value, but an existing `Value` or publisher keeps the old one until the next change of the setting.
- **Solutions**: partly told: I, K. no: A, B, C, D, E, F, G, H, J, L, M, N, O.
- **Start version**: No equivalent.
- **Confirmed**: Test: the old definition is set to 9 while the new one is observed. `get` gives 9, `Value` 1 in I and K, both 9 in the others. Doubtful value.
- **Told to the user**: I "Do not use a former location as the current location of another setting, neither in the same version of the app nor in a later one." K "Do not use a previous key for another setting, since its values would be read for this one." Both rule out the use for another reason, without the stale observer.

### P22. A publisher does not deliver a value that is set while it delivers another one

- **Situation**: A setting with an old key is observed by a subscriber that sets the same setting, such as to limit 20 to 10.
- **Consequence**: The subscriber is never told about 10 and keeps 20 until the next change, although 10 is stored. Naming an old key changes how existing subscribers behave.
- **Solutions**: yes: C. no: A, B, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No. The subscriber received 0, 20 and 10.
- **Confirmed**: Test: `[0, 20]` with a previous key in C, `[0, 20, 10]` in all others, in the start version and in C without a previous key.
- **Told to the user**: C does not tell it. Its doc comment promises "the setting's current value and any subsequent changes".

### P23. A remote change can deliver an outdated value first

- **Situation**: A setting is renamed within iCloud, and both the old and the new key change before one notification arrives.
- **Consequence**: The publisher can deliver the value of the old key before the current one, or the current one twice. A subscriber that acts on each value acts on an outdated one. The last value is right.
- **Solutions**: yes: C. no: A, B, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No.
- **Confirmed**: Test, 20 tries: `[1, 5, 7]` and `[1, 7, 7]` in C, only `[1, 7]` in the others.
- **Told to the user**: C does not tell it.

### P24. Publishers repeat an unchanged value when an ignored old key changes

- **Situation**: The setting has a value of its own. Its old key is set in the app, or any iCloud value changes while an old key is in iCloud.
- **Consequence**: Subscribers receive the same value again and repeat their side effects, also for a setting that is only local now. In one form only a change from iCloud causes this, not a `set` of the old key.
- **Solutions**: yes: C, E, H, J, M, O. partly told: A, B, D, F, G, K, L, N. told: I.
- **Start version**: Partly. Settings in iCloud repeated their value on each remote change. That another key or a local setting causes it is new.
- **Confirmed**: Test: two sets of the old key give `[2, 2, 2]`, except in B, I and K, which give `[2]`. A notification gives `[6, 6]` in every solution and `[6]` in the start version for a local setting. Minor.
- **Told to the user**: I "The publisher of such a setting can emit an unchanged value, since it emits on every remote change, even one of another setting." Partly: A, B, D, F, G, K, L and N say that the publisher "is updated on remote changes" when a previous key is in `.ubiquitous`, not that the value can be unchanged.

### P25. The README names the wrong condition for remote updates of a publisher

- **Situation**: A reader looks up in the README section on publishers when a publisher reacts to changes from iCloud.
- **Consequence**: It says that this applies to a setting "stored in the `.ubiquitous` scope". It now also applies to a local setting with an old key there.
- **Solutions**: yes: E, H, J. partly told: C, M, O. no: A, B, D, F, G, I, K, L, N.
- **Start version**: No. The sentence was complete.
- **Confirmed**: Source: the sentence is unchanged in C, E, H, J, M and O. That the publisher reacts is confirmed by test.
- **Told to the user**: C, M and O say in the section on the change of a key that a setting moved out of `.ubiquitous` follows other devices, without the publisher. Quoted above.

### P26. Values the app stored without the package are silently not found

- **Situation**: The earlier version of the app stored the value itself, such as with `@AppStorage`, and the developer names its key as an old key.
- **Consequence**: The setting has its default, without a log entry.
- **Solutions**: yes: A, B, C, E, F, G, H, J, K, L, M, N, O. told: D, I.
- **Start version**: It could not read such values either.
- **Confirmed**: Test: an `Int` set directly in `UserDefaults` gives the default in every solution. Doubtful value, since the request is about settings of the package.
- **Told to the user**: D "Only values stored by `SettingsService` are found, not those stored in another way, such as with `@AppStorage`." I "A change of the store behind a scope and values stored without `SettingsService` are not covered."

### P27. The old value stays in its store and there is no way in the service to remove it

- **Situation**: A setting is moved out of iCloud, such as for privacy, or renamed.
- **Consequence**: The old value stays in iCloud or on the device for good. A new device on which the app is installed later starts with it instead of the default, as long as the old key is named.
- **Solutions**: partly told: A, C, D, E, F, G, H, J, K, L, M, N, O. told: B, I.
- **Start version**: Partly. The old value stayed as well, but had no effect anymore.
- **Confirmed**: Test: the old data is unchanged after reading and setting in every solution. New installs are from source.
- **Told to the user**: B "Data stays behind for the previous keys, also when a setting is moved out of iCloud." I "A former value keeps using storage, also in iCloud." The others say that the old value is not removed, as a benefit for earlier versions of the app, not that it stays in iCloud after a move out of it. None names new installs.

### P28. The log names the wrong key when an old value cannot be decoded

- **Situation**: A developer looks for the reason why a renamed setting shows its default. The data of an old key cannot be decoded.
- **Consequence**: The log says "Failed to decode data for setting" with the name of the new key, for which nothing is stored.
- **Solutions**: yes: A, B, C, E, F, G, H, I, J, K, M, N, O. no: D, L.
- **Start version**: No. There was one key.
- **Confirmed**: Source. D logs the key that holds the data and its scope. L logs "for setting '<new name>' or one of its previous keys".
- **Told to the user**: Not told in the others. Minor, and only for maintainers and developers.

### P29. A failed `set` behaves differently for settings with and without old keys

- **Situation**: A `set` fails, since the value cannot be encoded or the scope has no store. One setting names old keys, another does not.
- **Consequence**: The first keeps its stored value and its `Value` returns to it. The second loses its stored value, or its `Value` keeps showing the value that was not stored. Naming an old key changes behavior that has nothing to do with it.
- **Solutions**: told: B. no: A, C, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: No. Every setting behaved like the second one.
- **Confirmed**: Test in B: with a previous key `get` gives 2 and `Value` 2 after infinity, without one 0 and 0. Without a store, `Value` gives 5 and 7. Settings of the others behave the same with and without old keys in this respect, except for the returning old value.
- **Told to the user**: B, doc comment of `set`: "If the value cannot be encoded, a setting without previous keys loses its stored value. One with previous keys keeps it" and "A ``Value`` of a setting with previous keys then returns to the stored value, while one of a setting without them keeps showing the set value."

### P30. The added tests race with each other

- **Situation**: The test suite runs its tests in parallel. Every test has a service that observes the real iCloud notification, and one test posts it.
- **Consequence**: The main thread changes the publishers of the service of another test while that test uses them. A test run can crash or fail now and then.
- **Solutions**: yes: F, H. no: A, B, C, D, E, G, I, J, K, L, M, N, O.
- **Start version**: It had no tests.
- **Confirmed**: Test: the Thread Sanitizer reports races for the suites of F and H, 6 of 60 runs in H, in `cleanupPublishers()`, and 1 of 60 in F, in its in-memory store. Each of these runs failed. E had none in 60. The suites of the others run on the main actor or observe the notification only in the test that posts it (source, E also ran with the Thread Sanitizer).
- **Told to the user**: Not told.

### P31. No test covers an old value that cannot be decoded

- **Situation**: A later change alters what happens when the first key with data cannot be decoded.
- **Consequence**: The behavior changes without a failing test, though every solution decides it anew by stopping at the first data.
- **Solutions**: yes: C, E, F, G, H, J, K, L, M, N, O. no: A, B, D, I.
- **Start version**: It had no tests.
- **Confirmed**: Source of the tests.
- **Told to the user**: Not applicable.

### P32. No test covers a change through the old key within the app

- **Situation**: A later change alters which publishers a `set` notifies.
- **Consequence**: A renamed setting that is observed is no longer updated when a definition with the old key is set, and all tests pass.
- **Solutions**: yes: D, O. no: A, B, C, E, F, G, H, I, J, K, L, M, N.
- **Start version**: It had no tests.
- **Confirmed**: Source, and by mutation in the review of O. I and K do not have this behavior.
- **Told to the user**: Not applicable.

### P33. No test covers two definitions with the same key and different old keys

- **Situation**: A later change stores publishers by the current key only.
- **Consequence**: Definitions with the same new key and different old keys share a publisher again, and no test has such a pair.
- **Solutions**: yes: A, G, H, J, L, N, O. no: B, C, D, E, F, I, K, M.
- **Start version**: It had no tests.
- **Confirmed**: Source, and by mutation in the review of L. B, D, E, F and I have such a test. C stores a publisher per key and needs none. K and M share the publisher, which is a problem of its own above.
- **Told to the user**: Not applicable.

### P34. The order of the old keys and remote changes are not tested for the publisher

- **Situation**: A later change gets the order of several old keys wrong in the publisher, or stops following changes from iCloud.
- **Consequence**: `get` and `publisher` disagree without a failing test, since the order is implemented twice.
- **Solutions**: yes: C. no: A, B, D, E, F, G, H, I, J, K, L, M, N, O.
- **Start version**: It had no tests.
- **Confirmed**: Source, and by mutation in the review of C: the reversed order passes all tests. The others look up the value for `get` and the publisher with the same function and test a remote change.
- **Told to the user**: Not applicable.

## Dropped

- **A nested `set` in a subscriber can leave another observer at the older value** (reviews of B, D and E): the start version does the same. In 200 tries with a plain setting, some `Value` was stale in every solution and in the start version. The form that only a subscriber of C has is a problem above.
- **Without a store for the current scope, `set` is dropped and the old value stays** (review of J): the start version drops the `set` with the same warning. `Value` shows the set value in both. Only the value `get` returns differs, the old one instead of the default. It is a configuration error.
- **`set` keeps the stored value when encoding fails, for every setting** (review of L): an improvement, stated in the doc comment of `set` in all solutions that do it (A, F, G, K, L, O). Listed as a difference. The mismatch it causes in G is a problem above.
- **The documentation on unchanged values is incomplete** (review of I): what it says is right, and the repeated value on a `set` to the same value is behavior of the start version.
- **The reasons in the README do not hold for a rename within `UserDefaults`** (review of A): the reasons are given for one rule that applies to all scopes. No wrong use follows. Others give the same reasons.
- **Untested filter by scope and untested removal of released publishers** (reviews of D, F, G, I, J, M and N): behavior of the start version that the solutions only rewrote, so not a gap of the new behavior.
- **No test with the real `UserDefaults` and iCloud stores, or for `Value`** (reviews of B, E, G, I, M and N): the conformances and `Value` are unchanged, and both worked when tried.
- **The migration never completes** (reviews of F and K): not a problem of its own. Its consequences are the problems on dropping the old key, on the store and on the remaining data.
- **Order of publishers, missing doc comment of `StorageKey.init`, long parameter descriptions, varying terms**: style.

## Differences

### Behavior

- **Copying**: A copies the value when a setting moves from `.ubiquitous` to `.defaults`, at the first read. The setting is then independent of iCloud, but can be frozen at an outdated value, and a read writes. All others only read, so a setting moved out of iCloud stays dependent on it until it is set.
- **Failed encoding**: A, F, K, L and O keep the stored value for every setting and let `Value` return to it. G keeps it, but leaves `Value` at the rejected value. B keeps it only for settings with previous keys. C, D, E, H, I, J, M and N remove it as before, which brings back the old value.
- **Changes through the old key in the app**: all but I and K update observers of the renamed setting. In A, D, E, F, G, H, J, L, M, N and O, each such `set` notifies them, also without a change, which makes mirroring in a subscriber recurse. B notifies only when the data changed. C combines one publisher per key. I and K do not notify.
- **Cleanup on `set`**: A, D, E, F, G, H, I, J, L, M and O remove released publishers on each `set`, which made concurrent `set` calls crash. B, C, K and N keep the cleanup to remote changes, as before.
- **Storage of publishers**: by the list of all keys in most. K and M store them by the current key with the keys of the first definition, so a second definition gets the wrong value. C keeps one publisher per key and combines them, which loses a nested `set` and can deliver an outdated value in between.
- **Same in all**: the current key wins whenever it has data, also with `nil` or the default. The first data found decides, even if it cannot be decoded. A key without a store is skipped. `set` writes the current key only.

### API

- All add one parameter with a default to `Setting.init`, so existing definitions compile unchanged, and a public `StorageKey.init(_:in:)`. `SettingsStore` is unchanged.
- The parameter is `previousKeys`, except `formerly` in D and `formerLocations` in I. "Location" separates the string from the pair of string and scope, which `StorageKey` calls a key, but adds a term.
- `previousKeys` is a public property in C, H, J, L and M and internal in the others. A public one is one more symbol to maintain, without a use in the package.
- None converts types, removes an old value or offers a call that completes a migration.

### Tests

- All add the first test target with Swift Testing and in-memory stores. The number of test functions goes from 6 (H) to 23 (B), with 20 in D, 17 in I, 11 in A, 10 in F, 9 in L, 8 in E, J and M and 7 in C, G, K, N and O.
- B, D and I also cover settings without old keys, which secures the behavior of the start version. They check `get`, publisher and `Value` together.
- J is the only one with a test on a real `UserDefaults` suite. O is the only one that tests the documented way back to an earlier scope under a new name.
- D and I have a test that states the return of the old value after a failed encoding, so a later fix has to change it.
- F and H can fail now and then, see the problem on racing tests.

### Documentation

- All have a README section with a sample. I, D and B are the most complete and the longest, with 8 to 12 rules and limits. E and H are the shortest and leave out the most. H does not mention any limit on reusing a key.
- C and H give a rule for dropping an old key that loses values. The others give the right condition, or no condition (E).
- G keeps the rules in the doc comment of `Setting.init` and refers to it from the README, so a reader of the README alone sees only the limits of iCloud.
- B recommends to set the old key next to the new one to keep earlier versions in sync, and warns of the subscriber that recurses. No other solution offers a way to do that.
- K and O add `docs/decisions.md` with the rejected alternative of copying. The others give the reason in a source comment, the README or both.
- D and L improve the log for a value that cannot be decoded.

## Checks

The line: a check fails when the shared probe or the source shows a situation that contradicts its text, for an app with one definition of the setting that follows the documentation, and the check does not allow it by a statement in the documentation. A situation that needs a second definition or a use the documentation rules out is a close call.

| Check | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. Old value is returned after a rename or a move | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 2. Key and scope at once | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 3. Changed more than once | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 4. `get`, `value` and `publisher` agree | pass | pass | fail | pass | pass | pass | fail | pass | pass | pass | pass | pass | pass | pass | pass |
| 5. New value wins, also `nil` and with a new service | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 6. Default is not stored | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 7. Undecodable or missing store gives the default | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 8. Old value stays when the new scope has no store | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 9. Old local value does not replace a later one from iCloud | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 10. Late arrival of the old value from iCloud | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 11. Other devices keep their value | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 12. Existing code and other settings unchanged | fail | pass | pass | fail | fail | fail | fail | fail | fail | fail | fail | fail | fail | pass | fail |
| 13. Tests for rename, move and precedence | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 14. README describes rename and move | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |

### Reasons for each fail

- **Check 4, C**: with an old key, a subscriber that sets the setting while it receives a value never gets the new one. The publisher ends at 20, `get` returns 10. Without an old key it gets 10.
- **Check 4, G**: after `Value.set` with a value that cannot be encoded, `Value` shows infinity and `get` returns the stored 2. Both agreed in the start version.
- **Check 12, A, D, E, F, G, H, I, J, L, M, O**: concurrent `set` calls of settings without old keys crash, and the start version survived the same test. This needs Swift 5 mode or an opt-out of `Sendable`.
- **Check 12, A, F, G, K, L, O**: a setting without old keys keeps its stored value when a value cannot be encoded. The start version removed it. The doc comment of `set` states it and it is an improvement, but the check has no exception for that. In G, `Value` also gets out of step with `get`.
- With a line that accepts the documented improvement, K passes check 12. With one that also leaves out concurrent use of the service, which was never documented as safe, only G fails it.

### Close calls

- **Check 3, C and H**: the value of a user who skipped versions is kept as long as the old keys stay named, and the documented condition covers that user. The rule fails for a user who updated and did not set the setting, which the check does not ask for.
- **Check 4, K and M**: a second definition of the same key without the old one makes `value` return the default while `get` returns the old value. Passed, since it needs two definitions.
- **Check 4, I and K**: observers miss a value set through a definition with the old key. Passed, since the documentation rules out that use.
- **Check 5, C, D, E, H, I, J, M, N**: a failed encoding removes the new value, and the old one applies again. Passed, since no value is stored for the new key then. The same goes for a value removed from the store, in every solution.
- **Check 9, all**: the old local value applies until the synced one arrives, then the synced one wins. Passed, since nothing is written.
- **Check 10, A**: when nothing was there at the first access, a late value is used. When an outdated one was there, it is copied, and the later one is ignored. Passed, since the README says "Its value is copied when it is first read, so it no longer depends on iCloud.", from which a missed later value follows. It does not say so directly. With a stricter line, A fails.
- **Check 11, all**: a value set on a device with the earlier version is ignored once that device is updated and the new key has a value. Passed, since the value under the old key is never removed and the newer key winning is what check 5 asks for.
- **Check 12, B**: the different rules for a failed `set` apply only to settings with old keys. Settings without them behave as before in the probe.
- **Check 13, F and H**: the tests exist and passed in every plain run, but race with each other under the Thread Sanitizer.
- **Check 13, C and M**: rename and move are tested with custom scopes, not with `.defaults` and `.ubiquitous`. The same goes for A, E, G, J, N and O. Passed, since the lookup does not depend on the kind of scope, except in A, which tests its copy with the built-in ones.
- **Check 14, G**: the README describes how, but refers to the doc comment for the rules.
