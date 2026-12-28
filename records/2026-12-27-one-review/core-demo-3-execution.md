# Execution: Demo Project

## Verification

Done on 2026-12-28 with Xcode 27.2, on macOS 27.2, an iPhone and an iPad with iOS 27.2 and an iPhone with iOS 26.5, all three simulators.

### Project

- **Builds**: `SnapCoreDemo` builds for macOS and the iOS Simulator, in the worktree and in a fresh clone in a folder named `fresh-clone`, without `config-private.xcconfig`. The code and the asset catalog cause no warnings. The only warning, "Metadata extraction skipped", comes from the build tools, since the app does not use AppIntents. Builds after an earlier one with another build folder also warn about its stale files.
- **Development team**: A test value in `config-private.xcconfig` shows up in the build settings. The build log names no `.xcconfig` file, so none is copied. This build ran without code signing. The file is removed.
- **Build settings**: iOS 17.0, macOS 15.0, iPhone and iPad (`1,2`), Swift 6.
- **Package**: `git diff 918f062 -- Sources Tests Package.swift Package.resolved` is empty. The tests of the package pass.
- **Leftovers**: `git status` shows only this document. The temporary simulators, the tests and the apps they installed on other simulators are removed. The ignored folder `.build` is removed as a whole, including the content it had before this stage.
- **Template**: Each step of `## Demo project` in `package-template.md` is met, except for the decision of the plan about the team id.

### Content

- **Names**: The ten names in the list match the public views and view modifiers in `Sources/SnapCore/SwiftUI/`.
- **iPhone and iPad**: Temporary UI tests opened each entry from the start of the app and changed the controls, with the expected effect of each.
  - They passed on the iPhone with iOS 26.5 and iOS 27.2 and on the iPad with iOS 27.2. An iPad with iOS 26.5 was not tested.
  - `ScrollViewWithBottomView`: With the keyboard, the bottom view moved to the end of the content and its counter was reset. Without `embedBottomOnOverflowWithKeyboard`, it stayed above the keyboard and kept its counter.
  - `modalPresentation` on the iPad: Each style opened and closed in both size classes, and the size class shown in an open sheet was the one of the window. When the size class became compact, the modal closed with `.automaticFixed` in all of six tries and with `.automaticDevice` in five. In the sixth, it stayed open as a sheet.
- **macOS**: Temporary tests with `swift test` hosted `ContentView` and each screen. The screens rendered and their controls had the expected effect, with these limits of the hosted window:
  - A click on an entry of the list did not open it, so the row was selected in code. Each entry then opened its screen.
  - A menu cannot open without a screen, so its options were chosen in code after the click.
  - The inspector of `modalPresentation` opened, but was drawn with a width of 0. A plain `inspector` behaved the same, so the cause is the hosted window. Closing the inspector with its button was not tested on macOS.
- **Screenshots**: Each screen shows no cut off or overlapping content on the iPhone, the iPad and macOS, and on the iPhone with the largest text size. Two texts were cut off at that size before. Both are fixed: a shorter text in the example of `ScrollViewWithBottomView`, and `StylePicker`, as described in [Decisions](#decisions).
- **Texts**: They match the source, `ideas.md` and the observations below. Each known defect is named and visible, or left out as the plan states.
- **App on macOS**: The built app was started and was still running after 8 seconds. Its window was not looked at.
- **README**: The link leads to the folder, and the section follows `## Requirements`.

### Observed workarounds

The tests passed with the same expectations on iOS 26.5 and iOS 27.2.

- **`EmptyNoSpaceView`**: `EmptyView` takes no space in any of the three places. `EmptyNoSpaceView` without padding takes:

  | Place | iOS | macOS 27.2 |
  |---|---|---|
  | Group in a row of the `Form` | A whole row of 52 points | No space |
  | Group in a stack | 15 points | 5 points |
  | Stack | 15 points | 13 points |

- **`PickerTapable`**: No difference to `Picker` in what a tap on the label does. It opens the menu with `.automatic` on iOS, and not with `.menu` or on macOS. On macOS, the replaced tint is visible with `.automatic`, `.inline`, `.menu` and `.radioGroup`, and not with `.palette` and `.segmented`.
- **`ToggleTapable`**: Only `ToggleTapable` reacts to a tap on the label with `.automatic` and `.switch`. With `.button`, and with `.checkbox` on macOS, `Toggle` reacts as well. When the binding rejects a change, `ToggleTapable` shows the new state and `Toggle` the value.
- **`ReloadOnAppearModifier`**: `onAppear` runs twice each time the content is created, and once without the modifier, also on macOS.

### Left to the user

- The effect of the workarounds on iOS 17 and macOS 15.
- A build for an iOS device, which needs the development team.
- The window of the macOS app, such as its size at launch, and the inspector of `modalPresentation` in it.
- The use with VoiceOver.
- How animations look, such as the bottom view moving into the content.

## Metrics

- **Build and test failures**:
  - Builds of the demo project: none failed.
  - Temporary UI tests: 4 failed runs, all because of the tests. One had no test target due to an error in the script that adds it. Two on the iPad had failing tests, one of them also exceeded the time limit of 600 seconds. One looked for the menu that `StylePicker` replaces at the largest text size.
  - Temporary tests on macOS: 8 failed runs. One did not compile because of strict concurrency. One failed since text recognition does not work in the sandbox. Five crashed when a menu opened, since the sandbox has no screen. One crashed when all tests ran in one process, and they passed when run one by one.

## Decisions

### How are long names of styles shown with a large text size?

- **Options**:
  - A `Picker` with the default style on each screen, which cuts off a name such as `automaticFixed` at the largest text size
  - A smaller text with `minimumScaleFactor`, which had no effect on the menu
  - The style `.navigationLink`, which does not exist on macOS and opens another screen
  - The style `.inline` for the accessibility text sizes only
- **Choice**: `.inline` for the accessibility text sizes, in a view `StylePicker` that the three screens with a style share.
- **Reason**: The names wrap, and the screens stay compact with the other text sizes.

### Where do the texts name the known defects?

- **Options**:
  - Within the text of the conditions
  - In a section of its own, `Known defects`, after the conditions
- **Choice**: A section of its own.
- **Reason**: A reader sees at once what is not intended.
