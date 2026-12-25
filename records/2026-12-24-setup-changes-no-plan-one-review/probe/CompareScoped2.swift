// Problems added with the solutions I to L. See CompareScoped.swift for the rules.
import Foundation
import Testing
@testable import SnapDependencies

/// Scope A starts, scope B starts, A ends, B ends. Calls `whileB` after A ended and before B ends.
private func overlap<A: Sendable, B: Sendable>(
	_ a: KeyPath<Dependencies, A> & Sendable, with makeA: @escaping @Sendable () -> A, inA: @escaping @Sendable () -> Void = {},
	_ b: KeyPath<Dependencies, B> & Sendable, with makeB: @escaping @Sendable () -> B, whileB: @Sendable () -> Void
) async {
	let started = CmpGate(), end = CmpGate()
	let first = Task.detached { await scopedAsync(a, with: makeA) { inA(); started.open(); await end.wait() } }
	await started.wait()
	await scopedAsync(b, with: makeB) {
		end.open()
		await first.value
		whileB()
	}
}

@Suite(.serialized) struct Scoped2Plain {
	init() { Dependencies.reset() }

	@Test func p22a_runningScopeKeepsOverrideDifferentKeys() async {
		await overlap(\.cmpService, with: { CmpStore("A") }, \.cmpOther, with: { CmpStore("B") }) {
			#expect(Dependencies.resolve(\.cmpOther).tag == "B")
		}
	}
	@Test func p22b_runningScopeKeepsOverrideSameKey() async {
		_ = Dependencies.resolve(\.cmpService)
		await overlap(\.cmpService, with: { CmpStore("A") }, inA: { _ = Dependencies.resolve(\.cmpService) }, \.cmpService, with: { CmpStore("B") }) {
			#expect(Dependencies.resolve(\.cmpService).tag == "B")
		}
	}
	@Test func p23a_nothingRemainsDifferentKeys() async {
		await overlap(\.cmpService, with: { CmpStore("A") }, \.cmpOther, with: { CmpStore("B") }) {}
		#expect(Dependencies.resolve(\.cmpService).tag == ".def")
		#expect(Dependencies.resolve(\.cmpOther).tag == ".def")
	}
	@Test func p23b_nothingRemainsSameKey() async {
		await overlap(\.cmpService, with: { CmpStore("A") }, inA: { _ = Dependencies.resolve(\.cmpService) }, \.cmpService, with: { CmpStore("B") }) {}
		#expect(Dependencies.resolve(\.cmpService).tag == ".def")
	}
	/// B overrides a dependent that was built with the override of A.
	@Test func p23c_noDependentRemains() async {
		await overlap(\.cmpService, with: { CmpStore("A") }, inA: { _ = Dependencies.resolve(\.cmpOwner) }, \.cmpOwner, with: { CmpOwner() }) {}
		#expect(Dependencies.resolve(\.cmpOwner).tag == ".def")
	}
	@Test func p24_optionalDependencyIsOverridden() {
		scoped(\.cmpOptional, with: { CmpStore("mock") }) { #expect(Dependencies.resolve(\.cmpOptional)?.tag == "mock") }
	}
}

/// The only override is the scoped one, resolved for the first time off the main actor.
@Suite struct Crash25OwnMainActorFactory {
	@Test func test() async {
		Dependencies.reset()
		await scopedMainAsync(\.cmpMain, onMainActor: { CmpMain("mock") }) {
			await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		}
	}
}
/// Resolved on the main actor first, but in a nested closure for another key.
@Suite struct Crash26MainActorAfterNestedClosure {
	@Test func test() async {
		Dependencies.reset()
		await scopedMainAsync(\.cmpMain, onMainActor: { CmpMain("mock") }) {
			await scopedAsync(\.cmpOther, with: { CmpStore("other") }) { await MainActor.run { _ = Dependencies.resolve(\.cmpMain) } }
			await Task.detached { _ = Dependencies.resolve(\.cmpMain) }.value
		}
	}
}
