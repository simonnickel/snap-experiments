import XCTest
final class T: XCTestCase {
  func launch(_ m: String) -> XCUIApplication { let a = XCUIApplication(); a.launchEnvironment["MODE"] = m; a.launch(); return a }
  func tapLabel(_ id: String) -> Bool { let a = launch("list")
    let l = a.staticTexts[id].firstMatch; let e = l.exists ? l : a.descendants(matching: .any).matching(NSPredicate(format: "label CONTAINS %@", id)).firstMatch
    XCTAssert(e.waitForExistence(timeout: 10)); print("PROBE frame \(id) \(e.elementType.rawValue) \(e.frame)")
    let row = a.cells.containing(NSPredicate(format: "label CONTAINS %@", id)).firstMatch
    let w = a.frame.width; let y = e.frame.midY
    _ = row
    a.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: min(e.frame.minX + 30, w * 0.25), dy: y)).tap()
    sleep(2)
    return a.buttons["Option1"].exists || a.staticTexts["Option1"].exists }
  func testPickers() { for id in ["LabelTapMenu", "LabelTapAuto", "LabelPlainMenu", "LabelPlainAuto", "LabelTapNav"] { print("PROBE \(id) opened=\(tapLabel(id))") } }
  func testToggles() { let a = launch("list")
    for id in ["LabelPlainToggle", "LabelTapToggle"] { let s = a.switches.containing(NSPredicate(format: "label CONTAINS %@", id)).firstMatch; let e = s.exists ? s : a.switches[id].firstMatch
      XCTAssert(e.waitForExistence(timeout: 10)); a.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: e.frame.minX + 40, dy: e.frame.midY)).tap(); sleep(1) }
    print("PROBE toggles \(a.staticTexts["plain"].label) \(a.staticTexts["tapable"].label)") }
  func testGroups() { let a = launch("groups"); sleep(2); for t in a.staticTexts.allElementsBoundByIndex where t.label.contains("=") { print("PROBE group \(t.label)") } }
  func testBottom() { for m in ["tall", "short"] { let a = launch(m); sleep(2); let d = a.screenshot().pngRepresentation; try! d.write(to: URL(fileURLWithPath: "/tmp/snap-probe-\(m).png")) } }
}
