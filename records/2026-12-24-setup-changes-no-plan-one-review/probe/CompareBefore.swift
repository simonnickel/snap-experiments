// Problems without `withOverride`. Runs in the solutions and in the repository without the change.
// A test states the wanted behavior, so a failure or a crash means the problem is present.
import Foundation
import Testing
@testable import SnapDependencies

@Suite(.serialized) struct BeforePlain {
	init() { Dependencies.reset() }

	@Test func b01_overrideKeepsUnrelatedInstance() {
		let store = Dependencies.resolve(\.cmpStore)
		Dependencies.override(\.cmpService) { CmpStore("mock") }
		#expect(Dependencies.resolve(\.cmpStore) === store)
	}
	@Test func b01_overrideResettingAllKeepsUnrelatedInstance() {
		let store = Dependencies.resolve(\.cmpStore)
		Dependencies.overrideResettingAll(\.cmpService) { CmpStore("mock") }
		#expect(Dependencies.resolve(\.cmpStore) === store)
	}
	@Test func b11_cachedDependentSeesOverride() {
		_ = Dependencies.resolve(\.cmpOwner)
		Dependencies.override(\.cmpService) { CmpStore("mock") }
		#expect(Dependencies.resolve(\.cmpOwner).tag == "mock")
	}
	@Test func b17_overridesDoNotRepeatUnrelatedBuild() async {
		let builds = CmpCounter()
		Dependencies.override(\.cmpStore) { builds.add(); usleep(5000); return CmpStore("slow") }
		let build = Task.detached { _ = Dependencies.resolve(\.cmpStore) }
		for _ in 0..<60 { Dependencies.override(\.cmpService) { CmpStore("x") }; usleep(1000) }
		await build.value
		#expect(builds.value == 1)
	}
	@Test func b18_overrideIsNotSeenByOtherTasks() async {
		Dependencies.override(\.cmpService) { CmpStore("mock") }
		let tag = await Task.detached { Dependencies.resolve(\.cmpService).tag }.value
		#expect(tag == ".def")
	}
	@Test func b24_optionalDependencyIsBuilt() {
		#expect(Dependencies.resolve(\.cmpOptional) != nil)
	}
	@Test func b20_resetIsAtomic() {
		let state = CmpCounter()
		for _ in 0..<2 { Thread.detachNewThread { while !state.stopped { _ = Dependencies.resolve(\.cmpService) }; state.add() } }
		var stale = 0
		for _ in 0..<20000 {
			Dependencies.override(\.cmpService) { CmpStore("mock") }
			Dependencies.reset()
			if Dependencies.resolve(\.cmpService).tag == "mock" { stale += 1 }
		}
		state.stop()
		while state.value < 2 { usleep(1000) }
		#expect(stale == 0)
	}
}

@Suite struct CrashB06MainActorOverrideAfterResettingAll {
	@Test func test() async {
		Dependencies.reset()
		Dependencies.override(\.cmpMain, onMainActor: { CmpMain("mock") })
		await MainActor.run { _ = Dependencies.resolve(\.cmpMain) }
		await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		Dependencies.overrideResettingAll(\.cmpService) { CmpStore("mock") }
		await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
	}
}
@Suite struct CrashB08OverrideInFactory {
	@Test func test() {
		Dependencies.reset()
		Dependencies.override(\.cmpStore) { Dependencies.override(\.cmpService) { CmpStore("mock") }; return CmpStore("built") }
		#expect(Dependencies.resolve(\.cmpStore).tag == "built")
	}
}
@Suite struct CrashB09Override {
	@Test func test() {
		Dependencies.reset()
		_ = Dependencies.resolve(\.cmpDeinit)
		Dependencies.override(\.cmpDeinit) { CmpDeinit() }
	}
}
@Suite struct CrashB09ResettingAll {
	@Test func test() {
		Dependencies.reset()
		_ = Dependencies.resolve(\.cmpDeinit)
		Dependencies.overrideResettingAll(\.cmpService) { CmpStore("mock") }
	}
}
@Suite struct CrashB09Reset {
	@Test func test() {
		Dependencies.reset()
		_ = Dependencies.resolve(\.cmpDeinit)
		Dependencies.reset()
	}
}
@Suite struct CrashB25OwnMainActorFactory {
	@Test func test() async {
		Dependencies.reset()
		Dependencies.override(\.cmpMain, onMainActor: { CmpMain("mock") })
		await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
	}
}
