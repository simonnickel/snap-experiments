// Problems added with the solutions M to P. See CompareScoped.swift for the rules.
import Foundation
import Testing
@testable import SnapDependencies

@Suite(.serialized) struct Scoped3Plain {
	init() { Dependencies.reset() }

	@Test func p15b_lastingOverrideOfSameKeyStays() {
		scoped(\.cmpService, with: { CmpStore("mock") }) { Dependencies.override(\.cmpService) { CmpStore("lasting") } }
		#expect(Dependencies.resolve(\.cmpService).tag == "lasting")
	}
	@Test func p16b_resetRemovesEarlierOverrideOfSameKey() {
		Dependencies.override(\.cmpService) { CmpStore("earlier") }
		scoped(\.cmpService, with: { CmpStore("mock") }) { Dependencies.reset() }
		#expect(Dependencies.resolve(\.cmpService).tag == ".def")
	}
	/// `cmpLate` stores `cmpService` at its first use, not in its init.
	@Test func p26_lateCaptureFromBeforeSeesOverride() {
		_ = Dependencies.resolve(\.cmpLate).tag
		scoped(\.cmpService, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpLate).tag == "mock") }
	}
	@Test func p27a_lateCaptureCachedBeforeDoesNotKeepOverride() {
		_ = Dependencies.resolve(\.cmpLate)
		scoped(\.cmpService, with: { CmpStore("mock") }) { _ = Dependencies.resolve(\.cmpLate).tag }
		#expect(Dependencies.resolve(\.cmpLate).tag == ".def")
	}
	@Test func p27b_lateCaptureBuiltInClosureDoesNotKeepOverride() {
		scoped(\.cmpService, with: { CmpStore("mock") }) { _ = Dependencies.resolve(\.cmpLate).tag }
		#expect(Dependencies.resolve(\.cmpLate).tag == ".def")
	}
	/// `cmpThreaded` resolves `cmpService` in its init, but on another thread.
	@Test func p28_dependentThroughOtherThreadSeesOverride() {
		_ = Dependencies.resolve(\.cmpThreaded)
		scoped(\.cmpService, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpThreaded).tag == "mock") }
	}
	@Test func p29_dependentThroughOtherThreadDoesNotKeepOverride() {
		scoped(\.cmpService, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpThreaded).tag == "mock") }
		#expect(Dependencies.resolve(\.cmpThreaded).tag == ".def")
	}
	@Test func p30_lastingOverrideOfSameKeyReachesCachedDependent() {
		_ = Dependencies.resolve(\.cmpOwner)
		scoped(\.cmpService, with: { CmpStore("mock") }) {
			Dependencies.override(\.cmpService) { CmpStore("lasting") }
			#expect(Dependencies.resolve(\.cmpOwner).tag == "lasting")
		}
	}
	@Test func p31_taskOutlivingClosureKeepsOverride() async {
		let end = CmpGate()
		let task = scoped(\.cmpService, with: { CmpStore("mock") }) { Task { await end.wait(); return Dependencies.resolve(\.cmpService).tag } }
		end.open()
		#expect(await task.value == "mock")
	}
	/// State of an unrelated dependency that is changed in the closure is undone.
	@Test func p32_unrelatedStateChangedInClosureIsUndone() {
		_ = Dependencies.resolve(\.cmpStore)
		scoped(\.cmpService, with: { CmpStore("mock") }) { Dependencies.resolve(\.cmpStore).count = 1 }
		#expect(Dependencies.resolve(\.cmpStore).count == 0)
	}
}
