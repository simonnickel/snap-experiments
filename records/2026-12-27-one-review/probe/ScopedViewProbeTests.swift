import Foundation
import SwiftUI
import AppKit
import Testing
@testable import SnapDependencies
final class PM: @unchecked Sendable { let l = NSLock(); private var v = 0; var n: Int { get { l.withLock { v } } set { l.withLock { v = newValue } } } }
final class PO: Sendable { let tag: String; init(_ t: String) { tag = t } }
extension Dependencies { var pA: PO { PO("orig") }; var pB: PO { PO("orig") }; var pStore: PM { PM() } }
func g<V: Sendable>(_ k: KeyPath<Dependencies, V>) -> V { @Dependency(k) var x; return x }
func p(_ n: String, _ v: Bool) { print("PROBE \(n)=\(v)") }
nonisolated(unsafe) var seen: [String: String] = [:]
@MainActor final class PMod { @Dependency(\.pA, resolve: .captured) var a }
struct VState: View { @State var m = PMod(); let k: String; var body: some View { let _ = (seen[k] = m.a.tag); Text(m.a.tag) } }
@Observable @MainActor final class OMod { @ObservationIgnored @Dependency(\.pA, resolve: .captured) var a }
struct VObs: View { @State var m = OMod(); var body: some View { let _ = (seen["obs"] = m.a.tag); Text(m.a.tag) } }
struct VPriv: View { @State private var m = PMod(); var body: some View { let _ = (seen["priv"] = m.a.tag); Text(m.a.tag) } }
struct VPass: View { let m: PMod; var body: some View { let _ = (seen["pass"] = m.a.tag); Text(m.a.tag) } }
struct VParent: View { var body: some View { VStack { VState(k: "child") } } }
@Suite(.serialized) struct Probe {
	@Test func all() async throws {
		g(\.pStore).n = 5
		let t = Task.detached { () -> Bool in true }; _ = await t.value
		let go = AsyncStream<Void>.makeStream(), inside = AsyncStream<Void>.makeStream()
		async let one: Void = Dependencies.withOverride(\.pA, with: { PO("m") }) { () async -> Void in inside.continuation.finish(); for await _ in go.stream {} }
		for await _ in inside.stream {}
		let other = await Task.detached { g(\.pStore).n }.value
		await Task.detached { Dependencies.override(\.pB) { PO("perm") } }.value
		go.continuation.finish(); await one
		p("P8", other != 5); p("P9", g(\.pB).tag == "orig")
		Dependencies.reset()
	}
	@MainActor @Test func view() async throws {
		let v = Dependencies.withOverride(\.pA, with: { PO("m") }) { AnyView(VStack { VState(k: "state"); VObs(); VPriv(); VParent(); VPass(m: PMod()) }) }
		let h = NSHostingView(rootView: v); h.frame = .init(x: 0, y: 0, width: 200, height: 200); h.layoutSubtreeIfNeeded(); try await Task.sleep(for: .milliseconds(100))
		print("VALS \(seen)"); p("P16state", seen["state"] == "orig"); p("P16child", seen["child"] == "orig"); p("P16passworks", seen["pass"] == "m")
	}
}
