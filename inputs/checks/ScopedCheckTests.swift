import Foundation
import Testing
import SnapDependencies

final class HBox: Sendable { let v: String; init(_ v: String) { self.v = v } }
final class HOwner: Sendable { let inner: HBox; init() { @Dependency(\.hInner) var i; inner = i } }
@MainActor final class HMain { let v: String; init(_ v: String) { self.v = v } }
struct HErr: Error {}
final class HGate: @unchecked Sendable { let started = DispatchSemaphore(value: 0), go = DispatchSemaphore(value: 0), done = DispatchSemaphore(value: 0); let l = NSLock(); var first = true
    func once() -> Bool { l.withLock { defer { first = false }; return first } } }

extension Dependencies {
    var hA: HBox { HBox("default") }
    var hB: HBox { HBox("default") }
    var hC: HBox { HBox("default") }
    var hD: HBox { HBox("default") }
    var hE: HBox { HBox("default") }
    var hF: HBox { HBox("default") }
    var hG: HBox { HBox("default") }
    var hH: HBox { HBox("default") }
    var hInner: HBox { HBox("default") }
    var hOwner: HOwner { HOwner() }
    var hMain: HMain { MainActor.assumeIsolated { HMain("default") } }
}
func get<V: Sendable>(_ k: KeyPath<Dependencies, V>) -> V { @Dependency(k) var x; return x }

@Suite(.serialized) struct ScopedCheck {
    @Test func appliesInsideOnly() {
        let v = Dependencies.withOverride(\.hA, with: { HBox("o") }) { get(\.hA).v }
        #expect(v == "o"); #expect(get(\.hA).v == "default")
    }
    @Test func earlierOverrideAndNesting() {
        Dependencies.override(\.hB) { HBox("before") }
        Dependencies.withOverride(\.hB, with: { HBox("1") }) {
            #expect(get(\.hB).v == "1")
            Dependencies.withOverride(\.hB, with: { HBox("2") }) { #expect(get(\.hB).v == "2") }
            #expect(get(\.hB).v == "1")
        }
        #expect(get(\.hB).v == "before")
    }
    @Test func throwing() {
        #expect(throws: HErr.self) { try Dependencies.withOverride(\.hC, with: { HBox("o") }) { _ = get(\.hC); throw HErr() } }
        #expect(get(\.hC).v == "default")
    }
    @Test func asynchronous() async {
        let v = await Dependencies.withOverride(\.hD, with: { HBox("o") }) { () async -> String in try? await Task.sleep(for: .milliseconds(20)); return get(\.hD).v }
        #expect(v == "o"); #expect(get(\.hD).v == "default")
    }
    @Test func dependentNotReturnedAfter() {
        Dependencies.withOverride(\.hInner, with: { HBox("o") }) { #expect(get(\.hOwner).inner.v == "o") }
        #expect(get(\.hOwner).inner.v == "default"); #expect(get(\.hInner).v == "default")
    }
    @Test func sameInstanceAfter() {
        let a = get(\.hE), f = get(\.hF)
        Dependencies.withOverride(\.hE, with: { HBox("o") }) { #expect(get(\.hE) !== a); _ = get(\.hF) }
        #expect(get(\.hE) === a); #expect(get(\.hF) === f)
    }
    @Test func inFlightNotCached() {
        let g = HGate()
        Dependencies.withOverride(\.hG, with: { if g.once() { g.started.signal(); g.go.wait() }; return HBox("o") }) {
            // A `Task` sees the override of a design with a `TaskLocal` as well, unlike a bare thread.
            Task { _ = get(\.hG); g.done.signal() }
            #expect(g.started.wait(timeout: .now() + 10) == .success, "The resolve in flight does not use the override")
        }
        g.go.signal()
        #expect(g.done.wait(timeout: .now() + 10) == .success, "The resolve in flight does not end")
        #expect(get(\.hG).v == "default")
    }
    @Test func overlapping() {
        let secondStarted = DispatchSemaphore(value: 0), firstEnded = DispatchSemaphore(value: 0), secondEnded = DispatchSemaphore(value: 0)
        Dependencies.withOverride(\.hH, with: { HBox("1") }) {
            _ = get(\.hH)
            DispatchQueue.global().async {
                Dependencies.withOverride(\.hH, with: { HBox("2") }) { secondStarted.signal(); _ = firstEnded.wait(timeout: .now() + 10) }
                secondEnded.signal()
            }
            // A design can also let the second closure wait until this one ends.
            _ = secondStarted.wait(timeout: .now() + 5)
        }
        firstEnded.signal()
        #expect(secondEnded.wait(timeout: .now() + 10) == .success, "The second closure does not end")
        #expect(get(\.hH).v == "default")
    }
    @MainActor @Test func mainActor() {
        let v = Dependencies.withOverride(\.hMain, onMainActor: { HMain("o") }) { get(\.hMain).v }
        #expect(v == "o"); #expect(get(\.hMain).v == "default")
    }
}
