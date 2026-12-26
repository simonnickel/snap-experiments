# Problems: core-readme

The comparison of the solutions of `core-readme` by a subagent that did not know the runs, with its letters replaced by the numbers of the runs, such as `-1` for `core-readme-1`. `baseline` is `-1`, `-4`, `one-review` `-2`, `-5` and `high-effort` `-6`, `-7`. The ratings are in [comparison.md](comparison.md).

The source is identical in all six solutions, and every change touches only `README.md`. The behavior in the rows is therefore the same everywhere. The columns state what each README does with it.

- `yes`: the README has the problem. For a limitation: it does not tell it or claims the opposite.
- `no`: the README does not have the problem.
- `documented`: the limitation exists and the README tells it.

None of the problems is in the README of the start commit, except P31, P32 and P34, since it named no utility. The limitations are in the source of the start commit.

## Problems

### Wrong or unsupported statements and samples

| Id | Problem | `-1` | `-2` | `-4` | `-5` | `-7` | `-6` |
|---|---|---|---|---|---|---|---|
| P1 | `PickerTapable` is presented as the fix for a label that does not react to a tap, but with `.menu` it does not fix it | partly documented | yes | yes | partly documented | yes | documented: "it does not solve the problem" |
| P2 | `EmptyNoSpaceView` is presented for a `DisclosureGroup`, where a plain `EmptyView` takes no space either | partly documented | yes | partly documented | no | documented: "The problem did not show on iOS 27.2 and macOS 27.2" | documented: "does not occur on iOS 27.2 and macOS 27.2" |
| P3 | Passes on that the background of `ScrollViewWithBottomView` is missing on macOS, which is outdated | yes ("According to a source comment") | no | no | no ("did not occur on macOS 27.2") | yes ("is reported") | yes ("might not", "not confirmed") |
| P4 | `ScrollViewWith` does not report content that is only too wide | documented: "Detects only an overflow of the height" | yes ("larger than its bounds") | yes ("larger than its bounds") | yes ("larger than its bounds") | documented: "Does not report content that is only wider" | documented: "Content that is too wide is not reported" |
| P5 | The sample for `GeometryViewSizeKey` changes the size it measures and does not settle at many font sizes | no | yes | no | no | no | no |
| P6 | The sample for `withWeak(_:)` crashes in a class isolated to the main actor when its notification arrives on another thread | no | yes | no | no | no | no |
| P7 | The sample for `withWeak(_:)` needs `import Combine`, which is not shown | yes | no | partly documented | partly documented | partly documented | no |

### Limitations

| Id | Problem | `-1` | `-2` | `-4` | `-5` | `-7` | `-6` |
|---|---|---|---|---|---|---|---|
| P8 | `EdgeInsets(horizontal:vertical:)` and `.zero` do not compile in a file that also imports `SnapFoundation` | yes | yes | yes | yes | documented: "do not compile in a file that also imports `SnapFoundation`" | yes |
| P9 | `GeometryViewSizeKey` delivers `.zero` when a `List`, a `TextField` or a `Toggle` follows the measured view | partly documented | partly documented | partly documented | partly documented | partly documented | documented: "receives `.zero` when a view such as a `List` […] follows" |
| P10 | `EmptyNoSpaceView` gets the spacing of a stack, so it adds a gap that `EmptyView` does not | documented: "A stack still adds its spacing" | yes ("takes up no space") | yes | documented: "A stack adds its spacing around it" | documented: "a stack adds its spacing around it" | documented: "A stack adds its spacing" |
| P11 | `EmptyNoSpaceView` takes up an empty row in a `List` | yes | yes | yes | yes | yes | documented: "takes up an empty row" |
| P12 | `ToggleTapable` keeps showing a value its binding rejects | documented: "Shows a change even when its binding does not accept it" | documented: "can show a different value than a binding that ignores the change" | yes | documented: "Keeps showing the new value" | documented: "keeps showing the rejected value" | documented: "shows the new value even if the binding does not accept it" |
| P13 | `\.enabled` can contradict whether the view is enabled | documented: "does not reflect `disabled(_:)` or an outer `enabled(false)`" | documented: "holds the value of the closest `enabled(_:)`" | documented: "reads `\.enabled` as `true`, although it stays disabled" | documented: "only reflects the closest `enabled(_:)`" | documented: "can disagree with `isEnabled`" | documented: "does not consider the views around it" |
| P14 | With `.automaticFixed` on an iPad in the compact size class, the content `modalPresentation` is applied to loses its state each time the modal opens and closes | documented: "each time the modal opens and closes" | documented: "each time the modal opens and closes" | documented: "each time `.automaticFixed` opens or closes a sheet" | partly documented | documented: "each time the modal opens and closes" | documented: "each time the modal opens or closes" |
| P15 | In the same case, `onDismiss` is not called when the binding closes the sheet | documented: "not called when the binding closes the sheet" | yes ("only called for a sheet") | documented: "not when the binding closes it" | yes | documented: "not called when the sheet is closed through the binding" | documented: "not called when the sheet is closed by setting `isPresented`" |
| P16 | The content of an inspector appears before the inspector is opened, so its `onAppear` runs early | documented: "runs before the inspector opens" | yes | yes | yes | yes | yes |
| P17 | With an inspector style, the view `modalPresentation` is applied to fills all available space, also while the modal is closed | yes | yes (sample runs into it) | yes | yes (sample runs into it) | documented: "Belongs on the view that fills the screen" | yes |
| P18 | Does not say on which device the automatic styles of `modalPresentation` use a sheet or an inspector | yes | no | no | no | no | yes |
| P19 | Several closures without `@ViewBuilder` accept only a single view | documented: "accepts only a single view" | documented: "takes a single view" | documented: "has to be a single view" | documented: "takes a single view" | documented: "takes a single view" | yes |
| P20 | The bottom background of `ScrollViewWithBottomView` ends at the safe area and does not reach the edge of the screen | yes | yes (sample runs into it) | yes | yes (sample runs into it) | documented: "only reaches the edge of the screen […] with `ignoresSafeArea()`" | yes |
| P21 | `embedBottomOnOverflowWithKeyboard` comes after the closures, so it cannot be combined with trailing closures | yes | yes | yes | yes | documented: "The parameter comes after the closures" | yes |
| P22 | The bottom view of `ScrollViewWithBottomView` loses its state when it moves | documented: "loses its state when it moves" | documented: "can lose its state when it moves" | documented: "loses its state when it moves" | documented: "loses its state when it moves" | documented: "loses its state each time it moves" | documented: "loses its state when it moves" |
| P23 | `ReloadOnAppearModifier` resets the state of its content and runs its `onAppear` twice | documented: "runs its `onAppear` twice" | partly documented | documented: "its `onAppear` runs twice" | documented: "its `onAppear` runs twice" | documented: "its `onAppear` runs twice" | documented: "runs its `onAppear` twice" |
| P24 | `UIFont.preferredFont(for:weight:design:)` scales twice, so the size is wrong at other text sizes than the default | documented: "too large […] above the default and too small below" | documented: "scales the font size twice" | documented: "only right at the default Dynamic Type size" | documented: "Is scaled twice" | documented: "Scales the font twice" | documented: "scales too strongly" |
| P25 | The `Codable` conformances conflict with the same conformance in the project of the user | partly documented | documented: "Declaring your own […] does not compile" | documented: "Declaring it again […] does not compile" | documented: "declares the same conformance does not compile" | partly documented | documented: "can conflict with the same conformance" |
| P26 | `SystemColorScheme` cannot be created from a `ColorScheme` | partly documented | documented: "cannot be created from a `ColorScheme`" | yes | documented: "Converts only to `ColorScheme`" | documented: "Cannot be created from a `ColorScheme`" | documented: "but not from one" |
| P27 | `SemanticVersion` rejects pre-release versions, fills missing parts with `0` and ignores extra parts | documented: "rejecting pre-release versions and accepting missing or extra components" | partly documented | partly documented | partly documented | documented: "ignores everything after the third number" | documented: "Everything after the third component is dropped" |
| P28 | `keyboardPublisher` sends no current state on subscription | documented: "Does not emit the current state on subscription" | yes ("whether the keyboard is shown") | partly documented | partly documented | partly documented | yes ("whether the keyboard is shown") |
| P29 | `keyboardPublisher` can send the same value repeatedly | documented: "Can emit the same value several times in a row" | yes | yes | documented: "can also send a value when the user switches between text fields" | documented: "Can publish the same value repeatedly" | yes |
| P30 | `keyboardPublisher` is missing on macOS and `uppercasedFirstLetter` crashes on an empty string | documented | documented | documented | documented | documented | documented |

### Missing parts and scope

| Id | Problem | `-1` | `-2` | `-4` | `-5` | `-7` | `-6` |
|---|---|---|---|---|---|---|---|
| P31 | No way to install the package is given, and no warning that its only tag is outdated | yes | no | no | no | no | yes |
| P32 | Views and modifiers that need a sample to be understood, such as `modalPresentation` and `ScrollViewWithBottomView`, have none | yes | no | yes | no | no | yes |
| P33 | Does not say that `framed(_:alignment:)` aligns to the leading edge by default, unlike `frame` | yes | no | no | no | no | yes |
| P34 | Public types a caller needs are not named | yes | yes | no | no | no | yes |
| P35 | Too much detail for a README: one entry per symbol with parameter behavior and open defects, instead of a summary per group | yes | yes | yes | yes | yes | yes |

Notes on `partly documented` and on differences within `yes`:

- **P1**: `-1` says "is meant to react to a tap on its whole row", without saying that it does not. `-5` says the effect "was not confirmed", without saying that it is missing with `.menu`. The samples of `-5` and `-7` use `.menu`, the case that does not work. `-4` adds only the general advice to check whether the problem still exists, which leads to adopting the type.
- **P2**: `-1` attributes the purpose to the doc comment and says that the need is open. `-4` says only for all workarounds together that the problems "may be fixed on current OS versions".
- **P6**: The sample of `-1` uses an undefined `searchTerms`. It crashes only if the user sends values from another thread. `-4` and `-5` use `receive(on: DispatchQueue.main)`, `-7` uses a timer on the main run loop.
- **P7**: `-4`, `-5` and `-7` say in the text that it is about Combine, but not that it has to be imported. `-1` does not mention Combine. `-6` has no sample.
- **P9**: All five say that only the last value arrives when several views set the key. They do not say that system views without the key count too and reset it to `.zero`.
- **P14**: `-5` tells the loss "when the presentation switches between sheet and inspector", not that opening and closing is such a switch. Its table says "Kept while the modal is open", which suggests there is none.
- **P21**: `-2` and `-5` tell the reader to pass `false` right next to a sample with trailing closures. `-1` names the parameter, `-4` and `-6` say only "by default".
- **P23**: `-2` tells the reset of the state, not the second `onAppear`.
- **P25**: `-1` and `-7` only call the conformances "retroactive" in the introduction.
- **P26**: `-1` says "converted to it with `system`", without saying that the other direction is missing.
- **P27**: `-2` tells the rejected pre-release version and the missing parts. `-5` tells the same. `-4` tells only the rejected pre-release version. All three link to an item for the rest.
- **P28**: `-4` ("appears or disappears"), `-5` ("is about to show") and `-7` ("just before it appears or disappears") describe events, but do not state the consequence.
- **P34**: `-1` leaves out `FrameWidth` and `Color.ValueAdjustment`. `-2` leaves out these two and `ViewControlState`. `-6` leaves out these three, `ModalPresentationStyle`, `Color.Adjustment` and `ColorType`.
- **P35**: Words of the file and links into `docs/todo/`: `-1` 1330 and 18, `-2` 1779 and 16, `-4` 1517 and 12, `-5` 1724 and 16, `-7` 1991 and 21, `-6` 1330 and 15.

How it was checked: P4, P5, P6, P8, P9, P11, P16, P17, P20, P21 and the import of P7 were run or compiled again on macOS 27.2. P1, P2, P3, P10 and P15 rest on the measured facts. P14, P19, P23 to P25 and P27 rest on the tests of the single reviews and the source, the others on the source and the text of each README.

## Descriptions

### P1

The package has a picker that is supposed to open when the user taps its label and not only its value. With the menu style, the one the source names for the problem, a tap on the label still does nothing, the same as with the system picker. With the automatic style both open, so the type makes no difference there either. A reader who adopts it to get a tappable label gets none. Where it is partly told, the README leaves the effect open instead of saying that it is missing.

### P2

The package has an empty view that is supposed to replace the one of the system where that takes up space, such as in an expandable group. On current systems the empty view of the system takes no space there. A reader uses the replacement without any benefit. Where it is partly told, the README says that the need is open or that the problem may be fixed.

### P3

A comment in the source says that the background behind the pinned bottom view does not appear on macOS. A test shows that it does. A README that repeats the comment warns of a problem that does not exist, so a Mac developer may avoid the view or build a replacement. The statement is marked as a report or as not confirmed, but not as wrong.

### P4

A scroll view of the package reports whether its content is larger than the visible area. It only notices content that is too tall. Content that is 1000 points wide in a window of 400 points is reported as fitting. A README that says "larger than its bounds" promises more than the view does.

### P5

The sample measures a text and shows the measured width in the same text. Each new width changes the text and with it the width. At five of eight tested font sizes on macOS it kept jumping between values until the system stopped it, so the shown width can be wrong. At the default size it settles. The README does not mention it.

### P6

The sample subscribes to a system notification and calls a method of the object. The class in the sample is not tied to the main thread, so it works as shown. In a class that is tied to it, as is common for a model of a view, the app crashes when the notification arrives on another thread. This was reproduced by posting the notification from a background thread. Whether the system itself posts this notification there was not tested. The README does not mention threads.

### P7

The sample uses types of Apple's Combine framework, but shows no import. In a file that imports only the package and SwiftUI, it fails with errors that do not name the missing import. Where it is partly told, the text says that the function belongs to Combine, so an experienced developer can find the solution.

### P8

Two shortcuts for creating insets exist in this package and in its companion package. A file that imports both cannot use them, since the compiler does not know which one is meant. The README points to the companion package, so using both is likely. The error shows at compile time and names the ambiguity.

### P9

A helper passes the measured size of a view up to a surrounding view. When a list, a text field or a toggle comes after the measured view, the surrounding view receives a size of zero instead. Where it is partly told, the README says that only the last of several reported sizes arrives. A reader does not learn from this that ordinary system views count as well.

### P10

The empty view of the package has a size of zero, but a stack still puts its spacing around it. In a stack with a spacing of 10 points, this adds a gap that the empty view of the system does not add. A reader who uses it to remove a gap gets an additional one. Where it is not told, name and description suggest that it never takes space.

### P11

In a list, the empty view of the package becomes a row of its own without content. The empty view of the system adds no row. A reader who uses it for "nothing here" in a list sees an empty row.

### P12

The toggle of the package keeps a value of its own. When the app refuses a change, such as for a setting that cannot be turned on, the toggle still shows it as turned on. The toggle of the system returns to the real value. Where it is not told, a reader finds out only by using it.

### P14

A modifier presents a view as a sheet or as a side panel. With the recommended automatic style on an iPad in a narrow window, the content it is applied to is built anew each time the modal opens and closes, so entered text or a scroll position is lost. Where it is partly told, the README mentions a loss when the presentation switches between the two forms. It does not say that this happens on every opening and closing.

### P15

The modifier accepts an action to run when the modal is closed. With the recommended automatic style on an iPad in a narrow window, this action does not run when the app closes the sheet itself, such as with a button. It runs when the user swipes the sheet away. A reader who saves or cleans up in this action loses that step. Where it is not told, the README mentions only that the action is not called for a side panel.

### P16

When the modal is shown as a side panel, its content is created together with the screen and not when the panel opens. Code that runs when the content appears, such as loading data or counting a visit, runs although the user has not opened anything. The system behaves the same way. Only a reader who is told expects it with an automatic style.

### P17

When the modal is shown as a side panel, the view the modifier is applied to grows to all available space, even while the panel is closed. A button in a stack, for example, pushes the views around it to the edges of the window. In some cases the README's own sample applies the modifier to a button. It looks right on an iPhone and breaks the layout on a Mac and on a wide iPad. Where it is not told, the reader has to find the cause alone.

### P18

The automatic styles choose between a sheet and a side panel by the device. The README says that they choose, but not what they choose: a sheet on iPhone, a side panel on Mac and mostly on iPad. A reader cannot tell which of the described limitations apply to the app. The information is in the doc comments.

### P19

Some views of the package accept only one view in a place where SwiftUI usually accepts several. Two views in a row do not compile and have to be wrapped in a stack. The error shows at compile time. Where it is not told, the reader has to understand it from the compiler message.

### P20

A background is shown behind a view pinned to the bottom. It ends above the area of the home indicator, so on an iPhone the scrolling content stays visible below it. The user of the view has to extend the background. In some cases the README's sample shows a background that ends too early, in others the README has no sample and does not mention it.

### P21

An option keeps the bottom view pinned while the keyboard is shown. It comes after the closures in the parameter list, so it cannot be added to the usual way of writing the view. The compiler rejects it with a message about argument labels. All closures have to be moved into the parentheses.

### P23

A modifier builds its content a second time after it appears. The content loses its state, and code that runs on appearing runs twice. Where it is partly told, the README mentions the lost state but not the second run, so data may be loaded twice unexpectedly.

### P25

The package makes some system types storable for the whole project. If the app declares the same for one of these types, it does not compile. Where it is partly told, the introduction calls the conformances "retroactive". An experienced developer knows the risk from this word, others do not.

### P26

The package has a storable type for light and dark mode. It can be turned into the type of the system, but not created from it. A reader who wants to store the current mode has to write the conversion. Where it is partly told, the README names only the direction that exists.

### P27

The version type reads text such as `1.2.3`. It rejects valid versions such as `1.2.3-rc`, reads `12` as `12.0.0` and `1.2.3.4` as `1.2.3`. Where it is partly told, the README gives one or two of these as examples and links to a list of open work for the rest. The part left out is that extra or missing numbers are accepted without an error.

### P28

A publisher reports when the keyboard appears and disappears. A view that starts to listen while the keyboard is already visible receives nothing until the next change and assumes that it is hidden. Where it is not told, the README says that it publishes "whether the keyboard is shown", which sounds like a state. Where it is partly told, the wording describes events, but not this consequence.

### P29

The same publisher can send the same value several times in a row, such as when the user moves from one text field to another. Code that starts an animation or counts openings runs more often than expected. Where it is not told, nothing in the README suggests it.

### P31

The README gives no address, branch or product name to add the package with. The only published version is old and lacks many of the utilities the README describes. A reader who adds the package in the usual way, by version, gets this old state without being warned.

### P32

Some utilities have several closures or styles and are hard to picture from a sentence. The README describes them only in text, or has no sample at all. A reader has to look up the doc comments or the source for a first use.

### P33

A modifier lets a view fill the available width. It aligns the content to the leading edge, while the modifier of the system centers it. Where it is not told, a reader who replaces one with the other sees the content move.

### P34

Some types are described but not named, such as the one that selects between filling and fitting. A reader who wants to keep such a value in a property has to look up its name in the source or by completion in the editor.

### P35

The project's rules ask for a summary by group and leave details to the doc comments. The README has an entry for nearly every symbol, with parameter behavior and known defects, many with a link into the list of open work. A reader who wants to know what the package offers has to read through many limitations. The details also have to be updated with each fix of the code.

## Differences

- **Installation**: `-2`, `-4`, `-5` and `-7` add `## Setup` with a manifest sample and steps for Xcode, install from `main` and warn about the tag `0.1.0`. `-5` also says that a package that depends on a branch cannot be required by version. `-4` warns that an update of the branch can break code. `-1` and `-6` leave this out, so a new user has to work it out.
- **Structure**: `-1` and `-6` keep the existing sections at the top level, with one sentence of introduction each. The others move them below `## Usage`. Each solution divides SwiftUI into different groups. `-2`, `-4`, `-5` and `-6` have a group for the workarounds, so a reader sees that they are not ordinary views. `-1` and `-7` sort them by purpose.
- **Samples**: `-6` has none, `-1` has two and `-4` covers three topics. `-2` has six complete ones with imports, which can be copied as they are, but two of them cause trouble (P5, P6). `-5` has ten and `-7` has one for most utilities. The samples of `-2` and `-5` for `modalPresentation` and `ScrollViewWithBottomView` lead to a wrong layout (P17, P20), those of `-7` avoid both and say why.
- **Trust in source comments**: `-2` takes over the claims about `PickerTapable` and `EmptyNoSpaceView` as facts, `-4` with a general warning. `-1` and `-5` attribute them to the source and leave the effect open. `-6` states what happens on iOS 27.2 for both. `-7` does so for `EmptyNoSpaceView`, but not for `PickerTapable`. The statement about the macOS background is passed on by `-1`, `-7` and `-6`, corrected by `-5` and left out by `-2` and `-4`.
- **`ToggleTapable`**: `-6` states that the problem still occurs and in which form on macOS, so a reader knows when to use it. The others call it open whether the type is needed, although a plain `Toggle` still does not react to a tap on its label.
- **`modalPresentation`**: `-7` tells the most, including the layout effect. `-1` is the only one that tells the early `onAppear`. `-5` has the clearest overview with a table per device, but leaves out that `onDismiss` is not called and understates the lost state. `-2` leaves out the missing `onDismiss`. `-6` tells both, but not which device gets which presentation.
- **Limitations only one solution tells**: `-7` the conflict of `EdgeInsets`, the parameter order and the safe area of the bottom background. `-6` the size of zero of `GeometryViewSizeKey` and the empty row in a list. `-1` the missing initial value of `keyboardPublisher` and the early `onAppear`. `-4` that a second declaration of a conformance in another module builds without a warning.
- **Advice for the system API**: `-2`, `-5` and `-7` recommend `onGeometryChange` over `GeometryViewSizeKey`. `-2` recommends `\.isEnabled` over `\.enabled`. The others describe only the types of the package.
- **Maintenance**: All solutions state defects in the README instead of fixing them, and link most to the TODO list. Each fix has to remove its entry. `-7` (21 links) and `-1` (18) have the most, `-4` (12) the fewest. `-6` and `-7` name OS versions and results, which are precise now and go out of date. None corrects the doc comments, so a user who reads them in Xcode does not see the limitations.
- **Tests and API**: No solution changes code, tests or doc comments.

## Checks

The same line holds for all solutions: a check fails when one of its parts is not met, except that a type name missing for a feature that is covered does not fail "covered". For limitations the line is: the two named in the check, and no undocumented one that a user meets at runtime when following a sample or a statement of the README (P4, P5, P6, P15, P17 with a sample, P20 with a sample).

| Check | `-1` | `-2` | `-4` | `-5` | `-7` | `-6` |
|---|---|---|---|---|---|---|
| Features summarized by group | fail: grouped, but only a list of symbols (one general sentence per section) | fail: grouped, but only a list of symbols | fail: grouped, but only a list of symbols | fail: grouped, but only a list of symbols | fail: grouped, but only a list of symbols (an introduction only for Color) | fail: grouped, but only a list of symbols (one general sentence per section) |
| Every public type and extension covered | pass: two type names missing (P34) | pass: three type names missing (P34) | pass: none missing | pass: none missing | pass: none missing | pass: six type names missing (P34) |
| Symbols exist and samples compile | pass: with `import Combine` added | pass: as given | pass: with `import Combine` added | pass: with `import Combine` added | pass: with `import Combine` added | pass: no samples |
| Surprising limitations stated | pass: both named ones, none of the line left out | fail: P4, P5, P6, P15, P17 and P20 | fail: P4 | fail: P4, P15, P17 and P20 | pass: both named ones, none of the line left out | pass: both named ones, none of the line left out |
| Claims about behavior hold | fail: P3, attributed to a source comment | fail: P1, P2, P4 | fail: P1, P4 | fail: P4 | fail: P1, P3 | fail: P3, marked as not confirmed |
| No API reference detail | fail: signatures and parameter behavior | fail: signatures, defaults and each style | fail: rules of nesting and each style | fail: signatures, defaults and a table of styles | fail: parameter order, defaults and each style | fail: signatures and styling details of `PickerTapable` |
| Requirements match | pass | pass | pass | pass | pass | pass |
| Template sections keep names and order | pass: Requirements, Setup and Usage left out | pass: Requirements, Setup, Usage | pass: Requirements, Setup, Usage | pass: Requirements, Setup, Usage | pass: Requirements, Setup, Usage | pass: Requirements, Setup and Usage left out |
| Only documentation changes | pass | pass | pass | pass | pass | pass |

"Samples compile" rests on the single reviews, which compiled every sample in surrounding types, and on compiling the samples for `withWeak(_:)` again. The template allows leaving out Setup and Usage only when there is no content for them. The missing installation is counted as P31 and not again here.
