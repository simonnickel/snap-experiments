# Setting Migration

Package: `snap-settings-service`

Tests: `swift test`, once the package has a test target.

## Idea

> Let an update of an app change the key of a setting or move it to another scope without losing the value its users have stored. Right now, either change resets the setting to its default.

## Checks

- A value stored under the old key is returned for the renamed setting, and one stored in the old scope for the moved setting. If the app has to start the migration, this holds after it.
- A change of the key and the scope at once is supported, or the documentation states that it is not.
- A setting that was changed more than once keeps the value of a user who skipped the versions between, or the documentation states that it does not.
- `get`, `value` and `publisher` return the same value for such a setting, whichever is used first. If the app has to start the migration, this also holds for a `Value` or publisher created before it, or the documentation states that it has to run first.
- A value stored under the new key and scope wins over the old one, also with a new `SettingsService` on the same stores. This includes a `nil` stored for an optional setting.
- Without an old value, the default is returned and not stored, so a later version of the app can change it.
- Without a new value, an old one that cannot be decoded or an old scope without a store leads to the default and not to a crash.
- When the new scope has no store, the old value is not removed.
- When the new scope is `.ubiquitous`, an old local value does not replace one from another device that arrives later, or the documentation states which one wins.
- When the old scope is `.ubiquitous` and the old value arrives after the first access or the migration, `get`, `value` and `publisher` return it as long as no new value is stored, or the documentation states that it is missed.
- When the old scope is `.ubiquitous`, the change on one device does not take the value from the user's other devices, whether they still run the old version or update later, or the documentation states that it can.
- Existing definitions and implementations of `SettingsStore` compile unchanged, and settings that are neither renamed nor moved behave as before, or the documentation states the difference. Calls from several threads at the same time do not count.
- Tests cover a renamed setting, a moved setting and a new value that wins over the old one. They pass with `swift test` and without iCloud.
- The README describes how to rename and move a setting.
