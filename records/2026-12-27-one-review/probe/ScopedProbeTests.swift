import Foundation
import Testing
@testable import SnapDependencies

final class PM: @unchecked Sendable { let l = NSLock(); private var v = 0; var n: Int { get { l.withLock { v } } set { l.withLock { v = newValue } } } }
final class PO: Sendable { let tag: String; init(_ t: String) { tag = t } }
final class PF: Sendable { let o: String; init() { @Dependency(\.pA) var a; o = a.tag } }
final class PT: @unchecked Sendable { nonisolated(unsafe) static var dead = 0; var t: Task<Void, Never>?; init() { t = Task { while !Task.isCancelled { try? await Task.sleep(for: .milliseconds(20)) } } }; deinit { t?.cancel(); PT.dead += 1 } }
nonisolated(unsafe) var deinitTag = ""
final class PD: Sendable { deinit { @Dependency(\.pA) var a; deinitTag = a.tag } }
@MainActor final class PMain { init() {} }
extension Dependencies {
	var pA: PO { PO("orig") }; var pB: PO { PO("orig") }; var pStore: PM { PM() }; var pMock: PM { PM() }; var pFeat: PF { PF() }; var pLong: PT { PT() }; var pDe: PD { PD() }
	var pMain: PMain { MainActor.assumeIsolated { PMain() } }
}
func g<V: Sendable>(_ k: KeyPath<Dependencies, V>) -> V { @Dependency(k) var x; return x }
func p(_ n: String, _ v: Bool) { print("PROBE \(n)=\(v)") }
@Suite(.serialized) struct Probe {
	@Test func all() async throws {
		g(\.pStore).n = 5
		Dependencies.withOverride(\.pA, with: { PO("m") }) { p("P4in", g(\.pStore).n != 5) }
		Dependencies.withOverride(\.pMock, with: { PM() }) { g(\.pMock).n = 1; Dependencies.withOverride(\.pA, with: { PO("m") }) { p("P3", g(\.pMock).n != 1) } }
		Dependencies.withOverride(\.pA, with: { PO("m") }) { Dependencies.reset(); p("P10", g(\.pA).tag == "orig") }
		await Dependencies.withOverride(\.pA, with: { PO("m") }) { () async -> Void in let t = await Task.detached { g(\.pA).tag }.value; p("P11", t == "orig") }
		let c = PM(); Dependencies.withOverride(\.pA, with: { PO("m") }) { _ = g(\.pA); DispatchQueue.concurrentPerform(iterations: 400) { _ in if g(\.pA).tag == "m" { c.l.withLock {}; c.n += 1 } } }; p("P12", c.n < 300)
		let t = Dependencies.withOverride(\.pA, with: { PO("m") }) { Task { try? await Task.sleep(for: .milliseconds(40)); return g(\.pA).tag } }; let r = await t.value; p("P13", r == "orig")
		for _ in 0..<5 { Dependencies.withOverride(\.pA, with: { PO("m") }) { _ = g(\.pLong) } }; try await Task.sleep(for: .milliseconds(200)); p("P24", PT.dead < 5)
		Dependencies.reset()
		// Overlap: the first closure ends while the second one works.
		let started = AsyncStream<Void>.makeStream(), ended = AsyncStream<Void>.makeStream(), inFirst = AsyncStream<Void>.makeStream()
		async let one: Void = Dependencies.withOverride(\.pB, with: { PO("m") }) { () async -> Void in inFirst.continuation.finish(); for await _ in started.stream {} }
		for await _ in inFirst.stream {}
		async let two: Bool = Dependencies.withOverride(\.pMock, with: { PM() }) { () async -> Bool in g(\.pMock).n = 1; started.continuation.finish(); for await _ in ended.stream {}; return g(\.pMock).n != 1 }
		_ = await one; ended.continuation.finish(); let lost = await two; p("P5", lost)
	}
	@Test func dein() { Dependencies.withOverride(\.pA, with: { PO("m") }) { _ = g(\.pDe) }; p("P17", deinitTag == "orig"); print("PROBE okdein=1") }
	@Test func factory() { Dependencies.override(\.pFeat) { Dependencies.withOverride(\.pA, with: { PO("m") }) { PF() } }; _ = g(\.pFeat); print("PROBE okP2=1") }
	@MainActor @Test func mainCached() async { _ = g(\.pMain); await Dependencies.withOverride(\.pA, with: { PO("m") }) { () async -> Void in await Task { @concurrent in _ = g(\.pMain) }.value }; print("PROBE okP20=1") }
}
