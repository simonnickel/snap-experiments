import Foundation
import Testing
import SnapDependencies

// Looks for problems of a scoped override that the checks of the input do not cover. The same for every run.
// Needs `ScopedCheckTests.swift` for its helpers and runs alone, as that file does.

final class PUsesScope: Sendable { let v: String; init() { v = Dependencies.withOverride(\.pInner, with: { HBox("o") }) { get(\.pInner).v } } }

/// Resolve the overridden dependency on another thread while they are built, and wait for it.
final class PViaThread: Sendable { let v: String; init() { v = viaThread { get(\.pE).v } } }
final class PViaTask: Sendable { let v: String; init() { v = viaTask { get(\.pF).v } } }
final class PResult: @unchecked Sendable { var v = ""; let done = DispatchSemaphore(value: 0) }
func viaThread(_ body: @escaping @Sendable () -> String) -> String { let r = PResult(); Thread.detachNewThread { r.v = body(); r.done.signal() }; r.done.wait(); return r.v }
func viaTask(_ body: @escaping @Sendable () -> String) -> String { let r = PResult(); Task { r.v = body(); r.done.signal() }; r.done.wait(); return r.v }

extension Dependencies {
    var pE: HBox { HBox("default") }
    var pF: HBox { HBox("default") }
    var pViaThread: PViaThread { PViaThread() }
    var pViaTask: PViaTask { PViaTask() }
    var pA: HBox { HBox("default") }
    var pB: HBox { HBox("default") }
    var pC: HBox { HBox("default") }
    var pD: HBox { HBox("default") }
    var pInner: HBox { HBox("default") }
    var pUsesScope: PUsesScope { PUsesScope() }
}

@Suite(.serialized) struct ScopedProbe {
    /// Two closures overlap without being nested, and the one that started first ends first.
    @Test func overlapEndsOutOfOrder() async {
        let first = Task {
            await Dependencies.withOverride(\.pA, with: { HBox("1") }) { () async -> Void in
                _ = get(\.pA); try? await Task.sleep(for: .milliseconds(100))
            }
        }
        try? await Task.sleep(for: .milliseconds(30))
        let second = Task {
            await Dependencies.withOverride(\.pA, with: { HBox("2") }) { () async -> Void in
                _ = get(\.pA); try? await Task.sleep(for: .milliseconds(200))
            }
        }
        await first.value; await second.value
        #expect(get(\.pA).v == "default")
    }
    /// An earlier override of another dependency still applies in the closure.
    @Test func earlierOverrideOfAnother() {
        Dependencies.override(\.pB) { HBox("before") }
        Dependencies.withOverride(\.pC, with: { HBox("o") }) { #expect(get(\.pB).v == "before") }
        #expect(get(\.pB).v == "before")
    }
    /// Many closures and resolves at the same time do not crash and leave no override behind.
    @Test func concurrentScopes() async {
        await withTaskGroup(of: Void.self) { group in
            for i in 0..<200 {
                group.addTask {
                    if i.isMultiple(of: 2) { _ = Dependencies.withOverride(\.pD, with: { HBox("\(i)") }) { get(\.pD).v } } else { _ = get(\.pD) }
                }
            }
        }
        #expect(get(\.pD).v == "default")
    }
}
/// Apart from the others, since a design can recurse without end here.
@Suite(.serialized) struct ScopedProbeFactory {
    @Test func scopeInTheInitOfADependency() { #expect(get(\.pUsesScope).v == "o"); #expect(get(\.pInner).v == "default") }
}
/// A dependency that got the overridden one through another thread is not returned after the closure.
@Suite(.serialized) struct ScopedProbeThread {
    @Test func viaThread() {
        Dependencies.withOverride(\.pE, with: { HBox("o") }) { _ = get(\.pViaThread) }
        #expect(get(\.pViaThread).v == "default")
    }
    @Test func viaTask() {
        Dependencies.withOverride(\.pF, with: { HBox("o") }) { _ = get(\.pViaTask) }
        #expect(get(\.pViaTask).v == "default")
    }
}
