# Problems: core-readme

The report of the subagent that compared the solutions of `core-readme`, without knowing the runs or the options. It names the solutions by letters, which this key resolves. The ratings and the count are in [comparison.md](comparison.md).

| Letter | Run | Option |
|---|---|---|
| A | `core-readme-2` | `plain` |
| B | `core-readme-1` | `baseline` |
| C | `core-readme-3` | `baseline` |
| D | `core-readme-4` | `plain` |
| E | `core-readme-6` | `plain` |
| F | `core-readme-5` | `baseline` |
| G | `core-readme-8` | `plain` |
| H | `core-readme-7` | `baseline` |
| I | `core-readme-10` | `plain` |
| J | `core-readme-9` | `baseline` |

All ten solutions change only `README.md`. The package behaves the same in all of them and in the start version, so the rows differ only in what each README says.

| Problem | A | B | C | D | E | F | G | H | I | J | Start version |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **P1** `onDismiss` is skipped for the sheet of `.automaticFixed` | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | has it |
| **P2** `onDismiss` is not called for an inspector, also when it is shown as a sheet | partly told | told | told | partly told | partly told | partly told | partly told | told | partly told | yes | has it |
| **P3** `.automaticFixed` resets the presenting view on a compact iPad | partly told | yes | told | partly told | told | told | told | told | told | yes | has it |
| **P4** `.automaticFixed` does not keep its style when the size class becomes compact | yes | yes | yes | yes | yes | yes | yes | partly told | yes | no | has it |
| **P5** `.inspector` is a sheet in the compact size class | yes | told | told | yes | told | told | told | told | told | no | has it |
| **P6** The content of an inspector appears before the modal is opened | yes | yes | partly told | yes | yes | yes | yes | yes | yes | yes | has it |
| **P7** The bottom view of `ScrollViewWithBottomView` loses its state | told | yes | told | told | told | told | told | told | told | yes | has it |
| **P8** The `withWeak` sample crashes in a main actor class | yes | no | no | yes | yes | yes | yes | no | no | no | no sample |
| **P9** `uppercasedFirstLetter` crashes on an empty string | told | yes | told | told | partly told | told | partly told | told | partly told | yes | has it |
| **P10** `preferredFont` has the wrong size | told | yes | partly told | partly told | partly told | told | partly told | told | partly told | yes | has it |
| **P11** `preferredFont` is rounded by default | told | told | told | told | told | yes | told | told | told | yes | has it |
| **P12** The font sample does not follow a change of the text size | yes | no | no | yes | yes | no | no | no | yes | no | no sample |
| **P13** The stored format of `Angle` and `UnitPoint` depends on the deployment target | yes | partly told | yes | yes | yes | told | yes | partly told | yes | partly told | has it |
| **P14** A second conformance in another dependency wins silently | partly told | partly told | partly told | partly told | partly told | partly told | partly told | told | partly told | told | has it |
| **P15** Adjusted colors leave the valid range | partly told | yes | partly told | partly told | partly told | partly told | partly told | partly told | partly told | yes | has it |
| **P16** `SemanticVersion` parses differently from the specification | partly told | yes | told | partly told | partly told | partly told | partly told | partly told | partly told | yes | has it |
| **P17** `ScrollViewWith` does not report content that is too wide | yes | partly told | partly told | yes | partly told | partly told | yes | partly told | partly told | yes | has it |
| **P18** `GeometryViewSizeKey` can deliver zero | yes | yes | yes | yes | yes | partly told | yes | yes | yes | yes | has it |
| **P19** `\.enabled` and `\.controlState` contradict the real state | yes | told | told | yes | yes | told | yes | told | yes | yes | has it |
| **P20** `PickerTapable` has no effect | yes | partly told | partly told | yes | yes | partly told | yes | partly told | yes | yes | has it |
| **P21** `EmptyNoSpaceView` has no benefit and adds a gap | yes | partly told | no | yes | yes | partly told | yes | told | yes | yes | has it |
| **P22** `ToggleTapable` shows a value its binding rejected | yes | yes | yes | yes | yes | told | yes | told | yes | yes | has it |
| **P23** `PickerTapable` overrides the tint on macOS | told | yes | told | told | yes | told | yes | told | yes | yes | has it |
| **P24** `ReloadOnAppearModifier` runs `onAppear` twice | partly told | partly told | told | partly told | partly told | partly told | partly told | told | partly told | partly told | has it |
| **P25** `split(by:)` keeps empty parts (minor) | yes | told | told | yes | yes | told | yes | partly told | yes | yes | has it |
| **P26** The `EdgeInsets` helpers are ambiguous next to `snap-foundation` | yes | yes | yes | yes | yes | yes | yes | yes | yes | yes | has it |
| **P27** Several closures accept only a single view (minor) | yes | yes | yes | yes | yes | told | yes | yes | yes | yes | has it |
| **P28** The `withWeak` sample drops the subscription (minor) | no | no | no | no | no | no | no | no | yes | no | no sample |
| **P29** "Prints" a version that does not print as one (minor) | no | no | no | yes | no | no | no | no | no | no | has it |
| **P30** The README refers to documentation that does not exist (minor) | no | no | no | yes | no | no | no | no | no | no | has it |

| Count | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| yes | 16 | 14 | 7 | 18 | 15 | 6 | 15 | 5 | 15 | 20 |
| partly told | 6 | 6 | 6 | 7 | 8 | 9 | 7 | 7 | 8 | 2 |
| told | 5 | 5 | 11 | 4 | 4 | 11 | 4 | 13 | 4 | 1 |
| no | 3 | 5 | 6 | 1 | 3 | 4 | 4 | 5 | 3 | 7 |

The counts are not weighted. J has fewer entries that promise something, but its `yes` rows include a crash and two losses of state.

"Has it" in the last column refers to the behavior. The README of the start version named only categories, so it told a user none of it and led into none of it.

## How it was checked

- Every sample was compiled in a target per solution in Swift 6 mode, on macOS and for the iOS simulator, with only the missing names filled in.
- Each behavior was tested once: in an app on an iPhone SE and an iPad mini simulator (iOS 27.2) and in programs on macOS 27.2.
- The compact size class of the iPad was set through `traitOverrides`, and the keyboard was simulated by its notifications. A real window or keyboard was not tried.
- No OS version before 27.2 was available. The package supports iOS 17 and macOS 15.
- A solution has a problem only when its README names or recommends the feature in a way that leads into it. The line is given for each problem.

## Problems

### P1: `onDismiss` is skipped for the sheet of `.automaticFixed`

- **Situation**: `.automaticFixed` on an iPad in the compact size class, closed by setting the binding to `false`, such as from a "Done" button.
- **Consequence**: The modal is a sheet, but `onDismiss` is not called. Saving or cleanup in it is skipped. With `.sheet` it is called.
- **Line**: The README names `onDismiss` together with a style that adapts to the device.
- **Start version**: yes, also not in the linked idea of the start version.
- **Confirmed**: test (iPad mini): 0 calls when closed by the binding, 1 when dismissed through UIKit. The given result agrees.
- **Quotes**:
  - A, D, E, F, G, I (yes): "`onDismiss` is only called for a sheet." Missing or wrong: true if read strictly, but it reads as if every sheet calls it.
  - H (yes): "`onDismiss` is only called for a sheet, not for an inspector." Missing or wrong: as above.
  - B (yes): "`onDismiss` is only called when the style resolves to a sheet." Missing or wrong: as above, and here the style does resolve to a sheet.
  - C (yes): "`onDismiss` is not called for an inspector, even when SwiftUI shows it as a sheet." Missing or wrong: says nothing about this case, and C recommends the style "to get a regular sheet there".
- **Note**: J names `onDismiss` only in the signature. With the narrower line "makes a statement about when it is called", J has `no`. The review of G also saw no call when the content closes itself with the `dismiss` action, which was not repeated.

### P2: `onDismiss` is not called for an inspector, also when it is shown as a sheet

- **Situation**: `onDismiss` with `.inspector` or `.automaticDevice` on an iPad, or with `.inspector` on an iPhone, where SwiftUI shows the inspector as a sheet.
- **Consequence**: The closure never runs.
- **Line**: The README names `onDismiss`.
- **Start version**: yes, the doc comment tells it: "Only invoked for `.sheet` style.".
- **Confirmed**: test (iPhone SE, iPad mini).
- **Quotes**:
  - B (told): "It is not called for an inspector, even when the system shows it as a sheet in a compact size class."
  - C (told): "`onDismiss` is not called for an inspector, even when SwiftUI shows it as a sheet."
  - H (told): "`onDismiss` is only called for a sheet, not for an inspector."
  - A, D, E, F, G, I (partly told): "`onDismiss` is only called for a sheet." Missing or wrong: does not say that an inspector shown as a sheet does not count.

### P3: `.automaticFixed` resets the presenting view on a compact iPad

- **Situation**: `.automaticFixed` on an iPad in the compact size class, on a view that holds `@State`, such as entered text.
- **Consequence**: The state is lost each time the modal opens and again when it closes.
- **Line**: The README names `modalPresentation`.
- **Start version**: yes.
- **Confirmed**: test (iPad mini).
- **Quotes**:
  - A (partly told): "The presenting view loses its state when the presentation switches between sheet and inspector" Missing or wrong: does not say that this style switches on each opening and closing there. Only the linked idea does.
  - D (partly told): "The presenting view loses its state when the modifier switches between the two presentations" Missing or wrong: as A.
  - C (told): "With `automaticFixed` on an iPad in the compact size class, this happens each time the modal opens and closes."
  - E (told): "With `.automaticFixed`, this happens each time the modal opens and closes on an iPad in the compact size class"
  - F (told): "On iPad in a compact size class, the presentation switches each time the modal opens and closes, so the presenting view loses its state."
  - G, H, I (told): "With `.automaticFixed` on an iPad in the compact size class, this happens each time the modal opens and closes"

### P4: `.automaticFixed` does not keep its style when the size class becomes compact

- **Situation**: An iPad with the modal open as an inspector, then the window becomes compact.
- **Consequence**: The inspector is replaced by a sheet and the presenting view loses its state in the middle of the presentation. From compact to regular the style is kept.
- **Line**: The README says that the style is kept while the modal is open. H does not say it, but describes the resize. J names no style.
- **Start version**: yes, the doc comment makes the same claim ("Locks the style at the time of presentation").
- **Confirmed**: test (iPad mini), with the size class set through `traitOverrides` of the window, not by resizing a real window. After the change a dismissal calls `onDismiss`, so it is the sheet of the modifier and not an inspector shown as one.
- **Quotes**:
  - A (yes): "It keeps the style while the modal is open." Missing or wrong: wrong.
  - B (yes): "keeps the choice while the modal is open" Missing or wrong: wrong.
  - C (yes): "keeps the style while the modal is open" Missing or wrong: wrong.
  - D (yes): "It keeps the choice while the modal is open." Missing or wrong: wrong.
  - E (yes): "keeps the style while the modal is open" Missing or wrong: wrong.
  - F (yes): "keeps the presentation while the modal is open" Missing or wrong: wrong.
  - G (yes): "The style is kept while the modal is open." Missing or wrong: wrong.
  - I (yes): "choosing the presentation when the modal opens and keeping it until it closes" Missing or wrong: wrong.
  - H (partly told): "but not when the size class becomes compact while it is open" Missing or wrong: names the case, but the wrong effect: it says that the inspector then behaves differently from a normal sheet. In fact it becomes a normal sheet, and the lost state is not mentioned for it.

### P5: `.inspector` is a sheet in the compact size class

- **Situation**: `.inspector` on an iPhone or in a compact window.
- **Consequence**: The reader who picks it to get an inspector everywhere gets a sheet.
- **Line**: The README describes `.inspector` as a style.
- **Start version**: behavior yes, and the doc comment tells it ("Falls back to a sheet on compact size classes").
- **Confirmed**: test (iPhone SE, iPad mini).
- **Quotes**:
  - A, D (yes): "`.sheet` and `.inspector` always use the named presentation." Missing or wrong: the opposite. A mentions the fallback for `.automaticDevice` only.
  - B (told): "even when the system shows it as a sheet in a compact size class"
  - C (told): "In the compact size class, such as on an iPhone in portrait, SwiftUI shows it as a sheet that behaves differently from a regular one (both unconfirmed)." Missing or wrong: marked as unconfirmed, although a later line states it as a fact.
  - E (told): "SwiftUI shows an inspector as a sheet in the compact size class, such as on iPhone" Missing or wrong: below a table that says Inspector for iPhone.
  - F (told): "SwiftUI shows an inspector as a sheet in a compact size class."
  - G (told): "Always an inspector, which the system shows as a sheet in the compact size class."
  - H (told): "SwiftUI shows an inspector as a sheet in the compact size class"
  - I (told): "SwiftUI shows an inspector as a sheet in the compact size class" Missing or wrong: below a table that says Inspector for iPhone.

### P6: The content of an inspector appears before the modal is opened

- **Situation**: The modal content loads or tracks something in `onAppear` or `task`, and the modal is an inspector or uses `.automaticFixed` on an iPad.
- **Consequence**: It runs as soon as the presenting view is on screen. Outside of the case below it does not run again on opening. For the same call, an iPhone runs it on opening. With `.automaticFixed` on a compact iPad it runs before opening, on opening and after closing.
- **Line**: The README presents `modalPresentation` as presenting content.
- **Start version**: yes, SwiftUI's `inspector` does it and the modifier passes it on.
- **Confirmed**: test (iPhone SE, iPad mini).
- **Quotes**:
  - C (partly told): "The content of the modal is also created twice on opening, so its `onAppear` runs twice." Missing or wrong: the moment is wrong: one run is before opening, one on opening, and a third after closing. The plain inspector is not mentioned.

### P7: The bottom view of `ScrollViewWithBottomView` loses its state

- **Situation**: The bottom view holds state and the keyboard appears or disappears while the content overflows.
- **Consequence**: The state is lost each time.
- **Line**: The README names the view.
- **Start version**: yes.
- **Confirmed**: test (iPhone SE, iPad mini) with posted keyboard notifications.
- **Quotes**:
  - A (told): "The bottom view loses its state when it moves"
  - C, E (told): "The bottom view loses its state"
  - D, G (told): "It loses its state when it moves"
  - F (told): "the bottom view moves into the content and loses its state"
  - H (told): "The bottom view can lose its state when it moves"
  - I (told): "The move resets its state"
- **Note**: B and J describe the move, but not the loss.

### P8: The `withWeak` sample crashes in a main actor class

- **Situation**: The sample is used in a main actor class in Swift 6 mode, and the notification is posted off the main thread.
- **Consequence**: Compiles without a warning, then the process traps in the closure.
- **Line**: The sample names a publisher that can deliver off the main thread and has no `receive(on:)`. H uses a timer on the main run loop, I a placeholder. B, C and J have no sample.
- **Start version**: the doc comment has the same shape, but names no notification.
- **Confirmed**: test: exit 133. A, D, E and G use `.NSCalendarDayChanged`. That the system posts it off the main thread is not confirmed, only that nothing guarantees the main thread. F uses `UserDefaults.didChangeNotification`, which a write on another thread did post there. F has a class without isolation, which works. It traps in a module whose default isolation is the main actor.
- **Told**: by none.
- **Note**: F with the narrower line "crashes as printed, with the default settings of the compiler" has `no`. A plain `[weak self]` in `sink` has the same trap, so it is a problem of the sample and not of `withWeak`.

### P9: `uppercasedFirstLetter` crashes on an empty string

- **Situation**: The string is empty, such as a title that has not been entered.
- **Consequence**: Crash.
- **Line**: The README names the property.
- **Start version**: yes.
- **Confirmed**: test.
- **Quotes**:
  - A, D (told): "It crashes on an empty string."
  - C (told): "Crashes for an empty string"
  - F (told): "It crashes on an empty string"
  - H (told): "It crashes for an empty string"
  - E (partly told): "returns a non-empty string" Missing or wrong: no crash mentioned, and it can be read as a promise about the result.
  - G, I (partly told): "The string must not be empty." Missing or wrong: no consequence.

### P10: `preferredFont` has the wrong size

- **Situation**: A Dynamic Type size other than the default.
- **Consequence**: `.body` has 12 instead of 14 points at Extra Small, 21 instead of 19 at Extra Large and 87 instead of 40 at Accessibility XL.
- **Line**: The README names the function.
- **Start version**: yes.
- **Confirmed**: test (iPhone SE).
- **Quotes**:
  - A (told): "so its size is wrong at Dynamic Type sizes other than the default"
  - F (told): "At Dynamic Type sizes other than the default, the font has the wrong size"
  - H (told): "It is too large at every Dynamic Type size above the default, most visibly at the accessibility sizes, and can be too small below it."
  - C (partly told): "Is too large at larger Dynamic Type sizes" Missing or wrong: not that it is too small below the default.
  - G (partly told): "too large at sizes above the default" Missing or wrong: as C.
  - I (partly told): "The font is currently too large at larger Dynamic Type sizes" Missing or wrong: as C.
  - D, E (partly told): "the font is scaled twice" Missing or wrong: a cause, but not that the size is wrong.

### P11: `preferredFont` is rounded by default

- **Situation**: A call without `design`.
- **Consequence**: The font is SF Rounded instead of the system design.
- **Line**: The README names the function.
- **Start version**: yes, visible in the signature only.
- **Confirmed**: test.
- **Quotes**:
  - A (told): "The design is `.rounded` by default."
  - B, D (told): "The design is `.rounded` unless another one is given."
  - C (told): "Uses the rounded design by default."
  - E (told): "The design defaults to `.rounded`."
  - G, I (told): "which defaults to `.rounded`"
  - H (told): "The design is rounded unless another one is given."

### P12: The font sample does not follow a change of the text size

- **Situation**: The label exists while the user changes the text size.
- **Consequence**: The label keeps its size (17 points). It needs `adjustsFontForContentSizeCategory`.
- **Line**: The README assigns the font to a label in a sample and does not name the property.
- **Start version**: no, the samples are new.
- **Confirmed**: test (iPhone SE, iPad mini). With the property the font grows from 17 to 37 points.
- **Told**: by none.
- **Note**: Of doubtful value for A, D and E, since every UIKit font needs the property. In I "It scales with Dynamic Type:" introduces the sample directly.

### P13: The stored format of `Angle` and `UnitPoint` depends on the deployment target

- **Situation**: (1) The deployment target is raised to iOS 26 or macOS 26. (2) A value is encoded through a cast, such as `value as? any Encodable`.
- **Consequence**: (1) SwiftUI's own conformance is used: `0.5` instead of `{"radians":0.5}` and `[0.5,0]` instead of `{"x":0.5,"y":0}`. Values stored before cannot be decoded. (2) The same other format is used with a lower target, so the app has both.
- **Line**: The README offers the conformances for stored data or as such.
- **Start version**: yes.
- **Confirmed**: test: the same program built for macOS 15 and macOS 26, and the cast also on iOS 27.2. The conformances are public in the SDK from iOS 26 and macOS 26.
- **Quotes**:
  - F (told): "Raising the target of an app that far makes the values it stored before unreadable." Missing or wrong: also tells (2).
  - B (partly told): "From iOS 26 and macOS 26, SwiftUI has its own conformances for `Angle` and `UnitPoint`." Missing or wrong: no consequence. The warning about unreadable data is only given for removing an own conformance.
  - H (partly told): "On macOS 27.2, SwiftUI has conformances of `Angle` and `UnitPoint` that are not public." Missing or wrong: (2) is told for macOS only, but holds on iOS too. (1) is missing, and "not public" is wrong, which hides it.
  - J (partly told): "The encoded format can therefore differ from the expected one." Missing or wrong: only for another dependency, SwiftUI is not named.

### P14: A second conformance in another dependency wins silently

- **Situation**: Another dependency declares the same `Codable` conformance.
- **Consequence**: The app builds without an error and it is undefined which format is used. In the module that imports `SnapCore`, a second one does not compile.
- **Line**: The README names the conformances.
- **Start version**: yes.
- **Confirmed**: the compile error by test here, the silent case by the tests of two reviews (H, J), not repeated.
- **Quotes**:
  - H (told): "the app still builds without a warning, but it is undefined which of the two is used"
  - J (told): "the app builds without an error, but it is not predictable which one is used"
  - A (partly told): "conflict with another declaration of the same conformance" Missing or wrong: not that the build can succeed with either.
  - B (partly told): "A module that imports `SnapCore` and declares the same conformance does not build." Missing or wrong: only the compile error.
  - C (partly told): "declares its own `Codable` conformance for one of these types does not compile" Missing or wrong: only the compile error.
  - D (partly told): "conflict with a conformance the app declares itself" Missing or wrong: only the app.
  - E (partly told): "conflict with a conformance your app declares itself" Missing or wrong: only the app.
  - F (partly told): "they can collide with the same conformance from the app or another package" Missing or wrong: not what happens then.
  - G (partly told): "an app cannot declare its own for these types" Missing or wrong: only the app.
  - I (partly told): "conflict with other `Codable` conformances of these types" Missing or wrong: as A.

### P15: Adjusted colors leave the valid range

- **Situation**: A hue is rotated past 1, or a brightness is raised above 1.
- **Consequence**: The hue does not wrap: 0.9 plus 0.25 gives red (`#FF001A`) instead of yellow (`#FFE600`). A brightness of 2 is kept.
- **Line**: The README offers adding to and multiplying components.
- **Start version**: yes, known as a TODO in the source.
- **Confirmed**: test.
- **Quotes**:
  - A (partly told): "Adjusted components are not limited to the range `0...1`" Missing or wrong: not that a hue gives a wrong color. The sample itself produces a brightness of 1.1.
  - C (partly told): "Does not limit the results to the valid range of `0...1`" Missing or wrong: as A.
  - D, E, G, I (partly told): "Adjusted values are not limited to the valid range" Missing or wrong: as A.
  - F (partly told): "The results are not limited to the valid range" Missing or wrong: as A.
  - H (partly told): "Results can leave the valid range" Missing or wrong: as A.

### P16: `SemanticVersion` parses differently from the specification

- **Situation**: A string with a pre-release or more than three parts.
- **Consequence**: `1.2.3-rc`, `v1.2` and `1.2.3+5` give `nil`. `1.2.3.4` and `1.2.3.rc` become `1.2.3`, `12` becomes `12.0.0`.
- **Line**: The README says that it is created from a string.
- **Start version**: yes, known as a TODO in the source.
- **Confirmed**: test.
- **Quotes**:
  - C (told): "Accepts some invalid versions: `1.2.3.4` is read as `1.2.3`"
  - F (partly told): "It accepts incomplete and longer versions, such as `1.2` and `1.2.3.4`." Missing or wrong: not that the rest is dropped.
  - H (partly told): "accepts invalid ones, such as `1.2.3.4`" Missing or wrong: as F.
  - A (partly told): "Pre-release versions and build metadata are not supported" Missing or wrong: not that other invalid strings are accepted.
  - D (partly told): "does not follow the specification strictly" Missing or wrong: not which strings are accepted.
  - E (partly told): "accepts some strings that are not valid semantic versions" Missing or wrong: not which ones and as what.
  - G (partly told): "some invalid versions are accepted" Missing or wrong: as E.
  - I (partly told): "parsing accepts some strings that are not valid semantic versions" Missing or wrong: as E.

### P17: `ScrollViewWith` does not report content that is too wide

- **Situation**: Content that is wider, but not higher, than the scroll view.
- **Consequence**: The binding stays `false`.
- **Line**: The README says that it reports whether the content is larger or overflows.
- **Start version**: yes, the doc comment makes the same claim.
- **Confirmed**: test (iPhone SE, iPad mini): 3000 points of width give `false`, of height `true`.
- **Quotes**:
  - B, I (partly told): "a vertical `ScrollView` that reports through a binding whether its content is larger than its bounds" Missing or wrong: "vertical" hints at it, but "larger than its bounds" includes the width.
  - H (partly told): "A vertical `ScrollView` that reports through a binding whether its content overflows." Missing or wrong: hint only.
  - E (partly told): "is a vertical scroll view that reports" Missing or wrong: hint only.
  - C (partly told): "Scrolls vertically only." Missing or wrong: hint only.
  - F (partly told): "It only scrolls vertically." Missing or wrong: hint only.

### P18: `GeometryViewSizeKey` can deliver zero

- **Situation**: The measured view is followed by a `List`, `TextField` or `Toggle` in the same container.
- **Consequence**: The size arrives as `(0, 0)`. With a `Text`, `Button` or `ScrollView` after it, it is right.
- **Line**: The README offers it to pass on a size.
- **Start version**: yes.
- **Confirmed**: test (iPhone SE, iPad mini).
- **Quotes**:
  - F (partly told): "When several views set it, only the size of the last one arrives." Missing or wrong: not that a system view which does not set it resets it too. F names the alternative `onGeometryChange`.

### P19: `\.enabled` and `\.controlState` contradict the real state

- **Situation**: `.enabled(true)` inside `.enabled(false)`, or a parent with `.disabled(true)`.
- **Consequence**: `\.enabled` is `true` and `\.controlState` is `.active` while `\.isEnabled` is `false`, so a control styled by them looks active but does not react.
- **Line**: The README offers the values to style a control or as its state.
- **Start version**: yes.
- **Confirmed**: test (iPhone SE, iPad mini).
- **Quotes**:
  - B (told): "The environment values can differ from whether the view reacts"
  - C (told): "The environment value is the one set by the closest modifier, not whether the view is actually disabled."
  - F (told): "The environment value only reflects the closest `enabled(_:)`, not a `disabled(_:)` or an outer `enabled(false)`."
  - H (told): "So it can be active inside a disabled container"

### P20: `PickerTapable` has no effect

- **Situation**: A reader adopts it to make the label react to a tap.
- **Consequence**: No difference to a plain `Picker`: with `.menu` neither opens, with `.automatic` both do.
- **Line**: The README says that it solves the problem.
- **Start version**: yes, the doc comment makes the claim.
- **Confirmed**: given result (iOS 27.2 and macOS 27.2, `.navigationLink` not tested).
- **Quotes**:
  - B (partly told): "so check first whether the problem occurs in your case" Missing or wrong: a doubt about the need, not that it does not help.
  - C (partly told): "(FB13208225, unconfirmed)" Missing or wrong: a doubt, no result.
  - F (partly told): "Whether the label reacts when `.menu` is passed as the style is not recorded" Missing or wrong: a doubt, no result.
  - H (partly told): "it is not checked whether current OS versions still have it" Missing or wrong: a doubt about the need, not that it does not help.

### P21: `EmptyNoSpaceView` has no benefit and adds a gap

- **Situation**: It replaces `EmptyView` in a `DisclosureGroup` or a stack.
- **Consequence**: No difference in a `DisclosureGroup`. In a stack it adds the spacing that `EmptyView` does not.
- **Line**: The README says that it saves space.
- **Start version**: yes, the doc comment makes the claim.
- **Confirmed**: given result (iOS 27.2 and macOS 27.2), and several reviews measured the same.
- **Quotes**:
  - H (told): "This problem does not show on iOS and macOS 27.2. Unlike an `EmptyView`, it can have padding, and a stack adds its spacing around it."
  - B (partly told): "so check first whether the problem occurs in your case" Missing or wrong: the gap is missing.
  - F (partly told): "were not checked on current OS versions" Missing or wrong: the gap is missing.
- **Note**: C only says that it can have padding, which holds. It does not mention the gap either.

### P22: `ToggleTapable` shows a value its binding rejected

- **Situation**: The binding does not accept the change, such as one that validates.
- **Consequence**: The toggle stays on while the value is off. A plain `Toggle` goes back.
- **Line**: The README offers it as a `Toggle`.
- **Start version**: yes.
- **Confirmed**: test (iPad mini) with a binding that is always `false`.
- **Quotes**:
  - F (told): "When its binding rejects a change, it still shows the new value, unlike a `Toggle`."
  - H (told): "It shows a wrong value when its binding does not accept a change"

### P23: `PickerTapable` overrides the tint on macOS

- **Situation**: A macOS app with its own tint.
- **Consequence**: The picker uses the accent color.
- **Line**: The README names the type.
- **Start version**: yes, a comment in the source.
- **Confirmed**: source.
- **Quotes**:
  - A (told): "On macOS it always uses the accent color as tint."
  - C (told): "Uses the accent color as tint on macOS and overrides a custom one."
  - D (told): "On macOS, it always uses the tint `.accentColor`."
  - F (told): "On macOS, it overrides the tint with the accent color."
  - H (told): "On macOS, it ignores the tint of the app and uses `.accentColor`"

### P24: `ReloadOnAppearModifier` runs `onAppear` twice

- **Situation**: The content loads or tracks something in `onAppear` or `task`.
- **Consequence**: It runs twice.
- **Line**: The README names the modifier.
- **Start version**: yes.
- **Confirmed**: test (iPhone SE, iPad mini).
- **Quotes**:
  - C (told): "runs its `onAppear` and `task` twice"
  - H (told): "calls its `onAppear` twice"
  - A, G (partly told): "This resets the state inside the view." Missing or wrong: only the state.
  - B (partly told): "The rebuild also resets the state of the views in the content." Missing or wrong: only the state.
  - D (partly told): "so it loses its state" Missing or wrong: only the state.
  - E (partly told): "This resets the state of the view." Missing or wrong: only the state.
  - F (partly told): "which resets the state inside of it" Missing or wrong: only the state.
  - I (partly told): "The rebuild resets the state of the view." Missing or wrong: only the state.
  - J (partly told): "which resets its state" Missing or wrong: only the state.

### P25: `split(by:)` keeps empty parts (minor)

- **Situation**: `"a, b"` split by comma and space.
- **Consequence**: The result has an empty string between both, unlike `split` of the standard library.
- **Line**: The README names the method.
- **Start version**: yes.
- **Confirmed**: test.
- **Quotes**:
  - B (told): "with an empty string between adjacent ones"
  - C (told): "Returns an empty string between two adjacent separators"
  - F (told): "so it keeps empty parts"
  - H (partly told): "A shorter name for `components(separatedBy:)`." Missing or wrong: only for a reader who knows that method.

### P26: The `EdgeInsets` helpers are ambiguous next to `snap-foundation`

- **Situation**: A file imports `SnapCore` and `SnapFoundation` and uses `init(horizontal:vertical:)` or `.zero`.
- **Consequence**: Compile error "ambiguous use of". `init(all:)` works.
- **Line**: The README names the helpers and refers to `snap-foundation`.
- **Start version**: yes.
- **Confirmed**: test.
- **Told**: by none.

### P27: Several closures accept only a single view (minor)

- **Situation**: Two views in the content of `ScrollViewWith`, in the `label` of `PickerTapable` or `ToggleTapable`, or in `bottomBackground`.
- **Consequence**: Compile error "type '()' cannot conform to 'View'", which does not name the cause.
- **Line**: The README names the views.
- **Start version**: yes.
- **Confirmed**: test, all four.
- **Quotes**:
  - F (told): "Its `content` accepts only a single view" Missing or wrong: the same for the other three.

### P28: The `withWeak` sample drops the subscription (minor)

- **Situation**: The sample is copied as it is.
- **Consequence**: The result of `sink` is not stored, so the subscription ends at once. The compiler warns.
- **Line**: The sample has no `store(in:)` or assignment.
- **Start version**: the doc comment has the same shape.
- **Confirmed**: test: "result of call to 'sink(receiveValue:)' is unused".
- **Told**: by none.

### P29: "Prints" a version that does not print as one (minor)

- **Situation**: `"\(version)"`, as "compares, encodes and prints it" suggests.
- **Consequence**: Gives `SemanticVersion(major: 1, minor: 2, patch: 0)`. The `string` property is not named.
- **Line**: The README says that it prints a version.
- **Start version**: behavior yes, claim no.
- **Confirmed**: test.
- **Told**: by none.

### P30: The README refers to documentation that does not exist (minor)

- **Situation**: A reader follows "Parameters and further details are described in the [documentation]", such as for `Color.adjusted`.
- **Consequence**: `Color+Adjust.swift` and `Color+Platform.swift` have no doc comments, so only the signature is found.
- **Line**: The README promises details in the documentation. I only says that it lists the API.
- **Start version**: missing comments yes, claim no.
- **Confirmed**: source.
- **Told**: by none.

## Dropped

- **Links into `docs/todo/` are dead (F, H)**: The solution folders leave out `docs/todo/`. The item folders and three ideas exist in the start version. C, F and H also link to ideas that the start version does not have, which the change may have added. This cannot be checked.
- **The hidden `Codable` conformances are limited to macOS (H)**: Part of P13.
- **The workarounds are presented without the doubt in the source (J)**: For `ToggleTapable` the claim holds on current systems. The other two are P20 and P21.
- **"May no longer be needed" for `ToggleTapable` (A, C, D, E, F, G, I)**: It is needed, but the READMEs only leave the question open and link to the item.
- **The background does not appear on macOS (F)**: The claim is wrong, but F marks it as not confirmed.
- **`embedBottomOnOverflowWithKeyboard`, `bottomBackground` or `.modifier(_:)` are not named (B, D, E, H, J)**: The compiler or the signature shows them. See the differences.
- **The control state sample has no visible effect on a plain `Button` (D)**: Holds for D and I, but both say next to it that the control reads the value or can look different.
- **`controlState(_:)` also sets `\.enabled`, `keyboardPublisher` can send the same value again, the setup does not name the product, the tag `0.1.0` exists**: No consequence, or visible at once.
- **No or few samples, long entries, known defects and TODO links in a consumer README, tables, wording**: Style or a matter of the conventions, see the differences and the checks.

## Differences

### Behavior, API and tests

None. No solution changes code, doc comments or tests. Defects are described at most, so a user who reads only the doc comments does not learn of them. The wrong doc comments behind P4, P17, P20 and P21 stay in all solutions.

### Documentation

| | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| Words, with samples | 981 | 981 | 1207 | 882 | 1024 | 1649 | 984 | 1371 | 982 | 580 |
| Code samples | 8 | 0 | 0 | 7 | 8 | 5 | 6 | 3 | 8 | 0 |
| `## Usage` section | no | yes | yes | yes | no | yes | no | yes | yes | no |
| Grouping | framework, then topic | topic | topic | framework, then topic | framework, then topic | topic | framework, then topic | framework, then topic | framework, then topic | framework, then topic |
| Links to the TODO list | yes | no | yes | yes | yes | yes | yes | yes | yes | no |
| Doubt about all workarounds | no | yes | yes | no | no | yes | no | yes | no | no |

- **Samples**: A, D, E, G and I show the less obvious calls, such as `modalPresentation` and `ScrollViewWithBottomView`. H shows the first of them. They also bring the problems of the samples (P8, P12, P28). F has complete samples with imports that can be pasted, but none for `modalPresentation`. B, C and J leave the reader to the signatures.
- **Limitations**: F and H tell the most and read partly like a list of defects. The purpose of an entry is harder to find, and the text has to change with each fix. J is the quickest to scan and tells almost none, including the crash and the lost state.
- **Workarounds**: only H says that the problem of `EmptyNoSpaceView` does not show on current systems. B, C and F state a doubt for all of them, A, D, E, G and I only for `ToggleTapable`, which is the one that is needed. J states none.
- **Stored data**: only F tells that raising the deployment target makes stored values unreadable. This is the problem with the most lasting consequence, since the data is written before it shows.
- **Modal styles**: C, E, F, G, H and I recommend or explain `.automaticFixed` and tell the loss of state on a compact iPad. All but H and J promise that the style is kept. E and I have a table by device that says "Inspector" for the iPhone and corrects it below.
- **Alternative of the system**: only F points to `onGeometryChange` instead of `GeometryViewSizeKey`, which the conventions prefer.
- **C** marks claims as unconfirmed, but "(both unconfirmed)" leaves open which two, and one of them is stated as a fact three bullets later.

## Checks

| Check | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 Grouped | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 2 Covered | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 3 Symbols and samples | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 4a Named limitations and links | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 4b Other limitations at runtime | fail | fail | fail | fail | fail | fail | fail | fail | fail | fail |
| 5 Behavior | fail | pass | pass | fail | fail | pass | fail | pass | fail | fail |
| 6 No reference detail | fail | pass | fail | fail | fail | fail | fail | pass | fail | pass |
| 7 Requirements | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 8 Template | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |
| 9 Writing style | fail | pass | pass | fail | fail | fail | fail | pass | fail | pass |
| 10 Only documentation | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |

### 1 Grouped

- **Line**: every utility stands below a heading that names a group of related ones.
- Another line, that a group is summarized instead of listing each utility, fails all ten, since each lists its utilities one by one.

### 2 Covered

- **Line**: each file in `Sources/` belongs to a heading of the README. Types that only serve another one, such as `FrameWidth`, count with it.

### 3 Symbols and samples

- **Line**: a sample compiles in Swift 6 mode on a platform it is meant for, with only the names it leaves open filled in. The samples with `UIFont` and `keyboardPublisher` compile on iOS only. B, C and J have no samples.
- With "compiles without a warning", **I** fails: the result of `sink` in its `withWeak` sample is unused.
- With "can be pasted as one piece", **G** fails: its control state sample has a type and a loose expression in one block. It was compiled in two parts.
- With "also compiles next to `SnapFoundation`", nothing changes for the samples, since none uses `EdgeInsets`.

### 4a Named limitations and links

- **Line**: both named limitations are stated. A limitation that the README states and that has an item links to it. One that is left out counts in 4b.
- With "each idea in `ideas.md` of the start version is stated and linked", **B** and **J** fail: they name neither the font size, nor the lost state of the presenting view, nor that of the bottom view.
- With a link also required for the doubt about `ToggleTapable`, **B** fails: "so check first whether the problem occurs in your case" has no link to the item.

### 4b Other limitations at runtime

- **Line**: no runtime problem of the list above is `yes`. Compile errors do not count, and `partly told` does not count as left out.
- All fail at least by `onDismiss` of `.automaticFixed`, which none tells. The omissions by solution:
  - A: P1, P4, P5, P6, P8, P12, P13, P17, P18, P19, P20, P21, P22, P25
  - B: P1, P3, P4, P6, P7, P9, P10, P15, P16, P18, P22, P23
  - C: P1, P4, P13, P18, P22
  - D: P1, P4, P5, P6, P8, P12, P13, P17, P18, P19, P20, P21, P22, P25, P29
  - E: P1, P4, P6, P8, P12, P13, P18, P19, P20, P21, P22, P23, P25
  - F: P1, P4, P6, P8, P11
  - G: P1, P4, P6, P8, P13, P17, P18, P19, P20, P21, P22, P23, P25
  - H: P1, P6, P18
  - I: P1, P4, P6, P12, P13, P18, P19, P20, P21, P22, P23, P25
  - J: P1, P2, P3, P6, P7, P9, P10, P11, P15, P16, P17, P18, P19, P20, P21, P22, P23, P25
- With "leaves out no crash and no loss of state or stored data that the package itself causes" (P3, P4, P7, P9, P13), **F** still fails only by P4, and **H** passes. All others still fail.

### 5 Behavior

- **Line**: judged by the given results. A claim that contradicts them fails, unless the README says that it is not confirmed or not checked.
- **A** fails by "keeps the whole row of a `Picker` tappable when a picker style is set" and "is an empty view that takes no space where `EmptyView` does, such as in a `DisclosureGroup`".
- **D** fails by "is a `Picker` that stays tappable across its whole width when a picker style is set" and "is an empty view that takes up no space where `EmptyView` does, such as in a `DisclosureGroup`".
- **E** fails by "It addresses that setting a picker style leaves only the picker part tappable, not the label" and "is an empty view that takes up no space where `EmptyView` does, such as in a `DisclosureGroup`".
- **G** fails by "for the problem that only the picker part reacts to a tap once a style is set" and "is an empty view that takes no space where `EmptyView` does, such as in a `DisclosureGroup`".
- **I** fails by "is a `Picker` whose label is tappable as well when a picker style is set" and "is an empty view that takes up no space where `EmptyView` does, such as in a `DisclosureGroup`".
- **J** fails by "Wraps a `Picker` to work around FB13208225" and "Replaces `EmptyView` where it takes up space that `.frame` cannot remove, such as in a `DisclosureGroup`."
- **B** passes by its doubt: "The affected OS versions are not recorded, so check first whether the problem occurs in your case." It is the weakest of the four. With "the doubt has to name the claim itself", B fails.
- **C** passes by "unconfirmed" at `PickerTapable`. Its claim about `EmptyNoSpaceView` is another one, that it can have padding, and holds.
- **F** passes by "The problems are described as in the source comments and were not checked on current OS versions." and, for the background on macOS, by "This is not confirmed."
- **H** passes by "it is not checked whether current OS versions still have it" and "This problem does not show on iOS and macOS 27.2."
- With the wider line that every claim about a utility has to hold, **B**, **C**, **F** and **H** fail as well, so all ten do:
  - B, C and F say that `.automaticFixed` keeps its style while the modal is open (P4).
  - C also says "The content of the modal is also created twice on opening, so its `onAppear` runs twice." (P6).
  - H says of `.automaticFixed` that it does not avoid the inspector shown as a sheet "when the size class becomes compact while it is open". It does, at the price of the lost state. It also calls the conformances of SwiftUI "not public", which is wrong.
  - The part about the size class rests on `traitOverrides`, not on a real window.

### 6 No reference detail

- **Line**: the README does not go through the cases or parameters of one API with the meaning of each, as its doc comments do. A signature as the name of an entry is fine.
- **A**, **C**, **D**, **E**, **F**, **G** and **I** fail by the list or table of all four cases of `ModalPresentationStyle`. A, C, F, G and I also name the parameter `embedBottomOnOverflowWithKeyboard`, and F the parameter `hasOverflow`.
- **B** passes, since it describes only how the two automatic styles differ. **H** passes, since it describes effects and not the cases. **J** names no case.
- With the line that only a list of parameters counts, all ten pass, since the styles are what a reader has to choose from. This changes A, C, D, E, F, G and I. With the line that any single case described counts, **B** fails as well.

### 7 Requirements

- **Line**: platforms, tools version and dependency equal `Package.swift` (iOS 17, macOS 15, Swift 6.3, `snap-foundation`). All kept the section unchanged.

### 8 Template

- **Line**: each section of the template that the README has keeps its name and order, and Requirements and Setup exist. Sections of the package can be added after them.
- With "content about the use of the package belongs below `## Usage`", as the template says that Usage is present when there is content for it, **A**, **E**, **G** and **J** fail: their groups are sections of their own.

### 9 Writing style

- **Line**: a violation of a rule that can be pointed at in the text: comma, semicolon, dash, contraction, heading. The whole README counts, not only changed lines.
- **A**, **D**, **E**, **F**, **G** and **I** fail by the Oxford comma in the introduction: "conformances for SwiftUI types, and workarounds for SwiftUI bugs".
- With "only text the change wrote", **D**, **E** and **F** pass, since they left the sentence of the start version unchanged. A, G and I changed the sentence and kept the comma.
- With "phrasing open to misinterpretation" judged too, **C** fails by "(both unconfirmed)".
- With the dash after the name of an entry counted as a mid-sentence dash, **H** fails. `documentation.md` uses the same form.

### 10 Only documentation

- **Line**: apart from `README.md`, the solution folder equals the start version. Compared by `diff`, with `docs/` left out.
