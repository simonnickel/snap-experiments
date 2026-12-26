import XCTest
final class T: XCTestCase {
	@MainActor func run(_ name: String, _ e: [String: String], swipe: Bool = false) {
		let a = XCUIApplication(); a.launchEnvironment = e; a.launch(); sleep(2)
		let size = a.staticTexts.matching(NSPredicate(format: "label BEGINSWITH 'size='")).firstMatch.label
		for _ in 0..<2 {
			a.buttons["Open"].tap(); let m = a.staticTexts["Modal"]; XCTAssert(m.waitForExistence(timeout: 5)); sleep(1)
			if e["AUTO"] != nil { sleep(3) } else if swipe { m.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: 0, dy: -200)).press(forDuration: 0.1, thenDragTo: a.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.98))) } else { a.buttons["CloseBinding"].tap() }
			sleep(2)
		}
		let l = a.staticTexts.allElementsBoundByIndex.map(\.label).filter { $0.contains("=") }
		print("PROBE \(name) \(size) \(l) buttons-open=\(a.buttons["Open"].isHittable)")
	}
	@MainActor func testAll() {
		run("button fixed", [:]); run("button sheet", ["STYLE": "sheet"]); run("button inspector", ["STYLE": "inspector"])
		run("auto fixed", ["AUTO": "plain"]); run("auto fixed noanim", ["AUTO": "noanim"]); run("noanim fixed", ["NOANIM": "1"]); run("swipe fixed", [:], swipe: true)
	}
}
