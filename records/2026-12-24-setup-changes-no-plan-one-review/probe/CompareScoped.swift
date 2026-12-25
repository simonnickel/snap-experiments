// Problems of `withOverride`, called through the shim `scoped` and `scopedAsync` that the script adds.
// A test states the wanted behavior, so a failure or a crash means the problem is present.
import Foundation
import Testing
@testable import SnapDependencies

/// Runs a scope of `\.cmpOther` in another task until `end` opens.
private func runOther(started: CmpGate, end: CmpGate) -> Task<Void, Never> {
	Task.detached {
		await scopedAsync(\.cmpOther, with: { CmpStore("other") }) { started.open(); await end.wait() }
	}
}

@Suite(.serialized) struct ScopedPlain {
	init() { Dependencies.reset() }

	@Test func p00_basics() async {
		let before = Dependencies.resolve(\.cmpService)
		scoped(\.cmpService, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpService).tag == "mock") }
		#expect(Dependencies.resolve(\.cmpService) === before)
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			await Task.yield()
			#expect(Dependencies.resolve(\.cmpService).tag == "mock")
			#expect(Dependencies.resolve(\.cmpOwner).tag == "mock")
		}
		#expect(Dependencies.resolve(\.cmpService) === before)
		#expect(Dependencies.resolve(\.cmpOwner).tag == ".def")
	}
	@Test func p01_unrelatedInstanceKeptInClosure() {
		let store = Dependencies.resolve(\.cmpStore)
		scoped(\.cmpService, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpStore) === store) }
	}
	@Test func p02_unrelatedInstanceBuiltInClosureKeptAfter() {
		let store = scoped(\.cmpService, with: { CmpStore("mock") }) { Dependencies.resolve(\.cmpStore) }
		#expect(Dependencies.resolve(\.cmpStore) === store)
	}
	@Test func p03a_outerMockKeptInInnerClosure() {
		scoped(\.cmpService, with: { CmpStore("mock") }) {
			let mock = Dependencies.resolve(\.cmpService)
			scoped(\.cmpOther, with: { CmpStore("other") }) { #expect(Dependencies.resolve(\.cmpService) === mock) }
		}
	}
	@Test func p03b_outerMockFirstResolvedInInnerClosureKeptAfter() {
		scoped(\.cmpService, with: { CmpStore("mock") }) {
			let mock = scoped(\.cmpOther, with: { CmpStore("other") }) { Dependencies.resolve(\.cmpService) }
			#expect(Dependencies.resolve(\.cmpService) === mock)
		}
	}
	@Test func p04_startOfOtherScopeKeepsMock() async {
		let started = CmpGate(), end = CmpGate()
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			let mock = Dependencies.resolve(\.cmpService)
			let other = runOther(started: started, end: end)
			await started.wait()
			#expect(Dependencies.resolve(\.cmpService) === mock)
			end.open()
			await other.value
		}
	}
	@Test func p05_endOfEarlierScopeKeepsMock() async {
		let started = CmpGate(), end = CmpGate()
		let other = runOther(started: started, end: end)
		await started.wait()
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			let mock = Dependencies.resolve(\.cmpService)
			end.open()
			await other.value
			#expect(Dependencies.resolve(\.cmpService) === mock)
		}
	}
	@Test func p11_dependentKeepsLastingOverrideAfterClosure() {
		_ = Dependencies.resolve(\.cmpOwner)
		let inside = scoped(\.cmpOther, with: { CmpStore("other") }) {
			Dependencies.override(\.cmpService) { CmpStore("lasting") }
			return Dependencies.resolve(\.cmpOwner).tag
		}
		let after = Dependencies.resolve(\.cmpOwner).tag
		let service = Dependencies.resolve(\.cmpService).tag
		// Only where the lasting override stays (p15), otherwise nothing is inconsistent.
		#expect(inside == after || service != "lasting", "owner inside \(inside), after \(after), service after \(service)")
	}
	@Test func p12_instanceOfLastingOverrideKeptAfterClosure() {
		let instance = scoped(\.cmpOther, with: { CmpStore("other") }) {
			Dependencies.override(\.cmpService) { CmpStore("lasting") }
			return Dependencies.resolve(\.cmpService)
		}
		let after = Dependencies.resolve(\.cmpService)
		#expect(after === instance || after.tag != "lasting", "after: \(after.tag)")
	}
	@Test func p13a_cachedDependentSeesOverride() {
		_ = Dependencies.resolve(\.cmpOwner)
		scoped(\.cmpService, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpOwner).tag == "mock") }
	}
	@Test func p13b_dependentOfOuterClosureSeesInnerOverride() {
		scoped(\.cmpService, with: { CmpStore("outer") }) {
			_ = Dependencies.resolve(\.cmpOwner)
			scoped(\.cmpService, with: { CmpStore("inner") }) { #expect(Dependencies.resolve(\.cmpOwner).tag == "inner") }
		}
	}
	@Test func p14_overrideEndsWithItsClosureWhileLaterOneRuns() async {
		let started = CmpGate(), end = CmpGate()
		let first = Task.detached {
			await scopedAsync(\.cmpService, with: { CmpStore("first") }) { started.open(); await end.wait() }
		}
		await started.wait()
		await scopedAsync(\.cmpOther, with: { CmpStore("other") }) {
			#expect(Dependencies.resolve(\.cmpService).tag == "first")
			#expect(Dependencies.resolve(\.cmpOwner).tag == "first")
			end.open()
			await first.value
			#expect(Dependencies.resolve(\.cmpService).tag == ".def")
			#expect(Dependencies.resolve(\.cmpOwner).tag == ".def")
		}
	}
	@Test func p15_lastingOverrideSetInClosureStays() {
		scoped(\.cmpOther, with: { CmpStore("other") }) { Dependencies.override(\.cmpService) { CmpStore("lasting") } }
		#expect(Dependencies.resolve(\.cmpService).tag == "lasting")
	}
	@Test func p16_resetInClosureRemovesEverything() {
		Dependencies.override(\.cmpService) { CmpStore("lasting") }
		let store = Dependencies.resolve(\.cmpStore)
		scoped(\.cmpOther, with: { CmpStore("other") }) {
			Dependencies.reset()
			#expect(Dependencies.resolve(\.cmpService).tag == ".def")
			#expect(Dependencies.resolve(\.cmpOther).tag == ".def")
		}
		#expect(Dependencies.resolve(\.cmpService).tag == ".def")
		#expect(Dependencies.resolve(\.cmpStore) !== store)
	}
	@Test func p17_scopesDoNotRepeatUnrelatedBuild() async {
		let builds = CmpCounter()
		Dependencies.override(\.cmpStore) { builds.add(); usleep(5000); return CmpStore("slow") }
		let build = Task.detached { _ = Dependencies.resolve(\.cmpStore) }
		for _ in 0..<60 { scoped(\.cmpService, with: { CmpStore("x") }) { _ = usleep(1000) } }
		await build.value
		#expect(builds.value <= 2)
	}
	@Test func p18_overrideIsNotSeenByOtherTasks() async {
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			let tag = await Task.detached { Dependencies.resolve(\.cmpService).tag }.value
			#expect(tag == ".def")
		}
	}
	/// Overlapping scopes in random order leave the state from before.
	@Test func p21_stressLeavesStateFromBefore() async {
		let before = Dependencies.resolve(\.cmpService)
		await withTaskGroup(of: Void.self) { group in
			for number in 0..<300 {
				group.addTask {
					await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
						_ = Dependencies.resolve(\.cmpOwner)
						try? await Task.sleep(for: .microseconds(number % 7 * 100))
					}
				}
			}
		}
		#expect(Dependencies.resolve(\.cmpService) === before)
		#expect(Dependencies.resolve(\.cmpOwner).tag == ".def")
	}
}

@Suite struct Crash06MainActorOverride {
	@Test func test() async {
		Dependencies.reset()
		Dependencies.override(\.cmpMain, onMainActor: { CmpMain("mock") })
		await MainActor.run { _ = Dependencies.resolve(\.cmpMain) }
		await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		}
	}
}
@Suite struct Crash07MainActorDefinition {
	@Test func test() async {
		Dependencies.reset()
		await MainActor.run { _ = Dependencies.resolve(\.cmpMain) }
		await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		}
	}
}
@Suite struct Crash08ScopeInFactory {
	@Test func test() {
		Dependencies.reset()
		Dependencies.override(\.cmpStore) { scoped(\.cmpService, with: { CmpStore("mock") }) { CmpStore("built") } }
		#expect(Dependencies.resolve(\.cmpStore).tag == "built")
	}
}
@Suite struct Crash09OverrideInClosure {
	@Test func test() {
		Dependencies.reset()
		scoped(\.cmpService, with: { CmpStore("mock") }) {
			_ = Dependencies.resolve(\.cmpDeinit)
			Dependencies.override(\.cmpDeinit) { CmpDeinit() }
		}
	}
}
@Suite struct Crash09ResettingAllInClosure {
	@Test func test() {
		Dependencies.reset()
		scoped(\.cmpService, with: { CmpStore("mock") }) {
			_ = Dependencies.resolve(\.cmpDeinit)
			Dependencies.overrideResettingAll(\.cmpStore) { CmpStore("mock") }
		}
	}
}
@Suite struct Crash09ResetInClosure {
	@Test func test() {
		Dependencies.reset()
		scoped(\.cmpService, with: { CmpStore("mock") }) {
			_ = Dependencies.resolve(\.cmpDeinit)
			Dependencies.reset()
		}
	}
}
@Suite struct Crash10EndOfClosure {
	@Test func test() {
		Dependencies.reset()
		scoped(\.cmpService, with: { CmpStore("mock") }) { _ = Dependencies.resolve(\.cmpDeinit) }
	}
}
@Suite struct Crash10EndOfEarlierClosure {
	@Test func test() async {
		Dependencies.reset()
		let started = CmpGate(), end = CmpGate()
		let other = runOther(started: started, end: end)
		await started.wait()
		await scopedAsync(\.cmpService, with: { CmpStore("mock") }) {
			_ = Dependencies.resolve(\.cmpDeinit)
			end.open()
			await other.value
		}
	}
}
