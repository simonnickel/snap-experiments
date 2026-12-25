import Foundation
@testable import SnapDependencies

final class CmpStore: @unchecked Sendable {
	let tag: String
	var count = 0
	init(_ tag: String = ".def") { self.tag = tag }
}

/// Holds the tag of `cmpService` at its init.
final class CmpOwner: Sendable {
	let tag: String
	init() { tag = Dependencies.resolve(\.cmpService).tag }
}

/// Resolves in its `deinit`.
final class CmpDeinit: Sendable {
	deinit { _ = Dependencies.resolve(\.cmpOther) }
}

@MainActor final class CmpMain {
	nonisolated let tag: String
	init(_ tag: String) { self.tag = tag }
}

/// Stores the tag of `cmpService` at its first use.
final class CmpLate: @unchecked Sendable {
	lazy var tag: String = Dependencies.resolve(\.cmpService).tag
}

/// Holds the tag of `cmpService` at its init, resolved on another thread.
final class CmpThreaded: Sendable {
	let tag: String
	init() {
		final class Box: @unchecked Sendable { var tag = "" }
		let box = Box(), done = DispatchSemaphore(value: 0)
		Thread.detachNewThread { box.tag = Dependencies.resolve(\.cmpService).tag; done.signal() }
		done.wait()
		tag = box.tag
	}
}

extension Dependencies {
	var cmpLate: CmpLate { CmpLate() }
	var cmpThreaded: CmpThreaded { CmpThreaded() }
	var cmpService: CmpStore { CmpStore() }
	var cmpOther: CmpStore { CmpStore() }
	var cmpStore: CmpStore { CmpStore() }
	var cmpOptional: CmpStore? { CmpStore() }
	var cmpOwner: CmpOwner { CmpOwner() }
	var cmpDeinit: CmpDeinit { CmpDeinit() }
	var cmpMain: CmpMain { MainActor.assumeIsolated { CmpMain(".def") } }
}

final class CmpCounter: @unchecked Sendable {
	private let lock = NSLock()
	private var number = 0
	private var flag = false
	func add() { lock.withLock { number += 1 } }
	var value: Int { lock.withLock { number } }
	func stop() { lock.withLock { flag = true } }
	var stopped: Bool { lock.withLock { flag } }
}

/// Opens once, for a single waiting task.
final class CmpGate: Sendable {
	private let stream: AsyncStream<Void>
	private let continuation: AsyncStream<Void>.Continuation
	init() { (stream, continuation) = AsyncStream.makeStream() }
	func open() { continuation.finish() }
	func wait() async { for await _ in stream {} }
}
