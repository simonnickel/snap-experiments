// The checks of `inputs/setting-migration.md` that a test can show, written before a solution was read.
// Copy it into the test target of a solution and adjust only the section "Adapter" to its API.
// A failed test of a documented limit is no failed check, so compare it with the documentation of the solution.

import Combine
import Foundation
import Testing
@testable import SnapSettingsService

final class CheckStore: SettingsStore {
	var values: [String: Data] = [:]
	func get(_ key: SettingsService.StorageKey) -> Data? { values[key.name] }
	func set(_ key: SettingsService.StorageKey, to data: Data?) { values[key.name] = data }
}

typealias Place = (name: String, scope: SettingsService.Scope)

// MARK: - Adapter

/// A setting that was stored in the `old` places before, the latest one first.
func migrated<T: Codable & Sendable>(_ new: Place, from old: [Place], default value: T) -> SettingsService.Setting<T> {
	SettingsService.Setting<T>(new.name, in: new.scope, default: value)
}

/// Starts the migration, for a solution where the app has to do that.
func migrate<T>(_ setting: SettingsService.Setting<T>, in service: SettingsService) {}

// MARK: - Checks

@MainActor
@Suite(.serialized)
struct MigrationCheckTests {

	let local = CheckStore()
	let cloud = CheckStore()
	let custom = CheckStore()

	let customScope = SettingsService.Scope.custom(id: "check")

	func service(custom hasCustom: Bool = true) -> SettingsService {
		var stores: [SettingsService.Scope: SettingsStore] = [.defaults: local, .ubiquitous: cloud]
		if hasCustom { stores[customScope] = custom }
		return SettingsService(storesForCustomScopes: stores)
	}

	func data<T: Encodable>(_ value: T) -> Data { try! JSONEncoder().encode(value) } // Encodes only plain values.

	func remoteChange() async throws {
		NotificationCenter.default.post(name: NSUbiquitousKeyValueStore.didChangeExternallyNotification, object: nil)
		try await Task.sleep(for: .milliseconds(100))
	}

	enum Access: CaseIterable { case get, value, publisher }

	func read<T>(_ setting: SettingsService.Setting<T>, _ access: Access, in service: SettingsService) -> T? {
		switch access {
			case .get: return service.get(setting)
			case .value: return service.value(setting).value
			case .publisher:
				var result: T?
				let subscription = service.publisher(setting).sink { value in result = value }
				subscription.cancel()
				return result
		}
	}

	// MARK: Rename and move

	@Test(arguments: Access.allCases)
	func renamed(first: Access) {
		local.values["old"] = data(5)
		let setting = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(read(setting, first, in: service) == 5)
		for access in Access.allCases { #expect(read(setting, access, in: service) == 5) }
	}

	@Test(arguments: Access.allCases)
	func moved(first: Access) {
		local.values["key"] = data(5)
		let setting = migrated(("key", .ubiquitous), from: [("key", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(read(setting, first, in: service) == 5)
		for access in Access.allCases { #expect(read(setting, access, in: service) == 5) }
	}

	@Test func renamedAndMoved() {
		local.values["old"] = data(5)
		let setting = migrated(("new", .ubiquitous), from: [("old", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(service.get(setting) == 5)
	}

	@Test func skippedVersions() {
		local.values["oldest"] = data(5)
		let setting = migrated(("new", .ubiquitous), from: [("old", .ubiquitous), ("oldest", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(service.get(setting) == 5)
	}

	@Test func latestOldValueWins() {
		local.values["oldest"] = data(5)
		local.values["old"] = data(6)
		let setting = migrated(("new", .defaults), from: [("old", .defaults), ("oldest", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(service.get(setting) == 6)
	}

	/// For a solution where the app starts the migration: a `Value` and a publisher from before it follow it.
	@Test func observersCreatedBefore() {
		local.values["old"] = data(5)
		let setting = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let service = service()
		let value = service.value(setting)
		var published: Int?
		let subscription = service.publisher(setting).sink { new in published = new }
		migrate(setting, in: service)
		#expect(value.value == 5)
		#expect(published == 5)
		subscription.cancel()
	}

	// MARK: New value wins

	@Test func newValueWins() {
		local.values["old"] = data(5)
		local.values["new"] = data(7)
		let setting = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		for access in Access.allCases { #expect(read(setting, access, in: service) == 7) }
	}

	@Test func setValueWinsInNewService() {
		local.values["old"] = data(5)
		let setting = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let first = service()
		migrate(setting, in: first)
		first.set(setting, to: 8)
		#expect(first.get(setting) == 8)
		let second = service()
		migrate(setting, in: second)
		#expect(second.get(setting) == 8)
	}

	@Test func storedNilWins() {
		local.values["old"] = data(5)
		let setting: SettingsService.Setting<Int?> = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let first = service()
		migrate(setting, in: first)
		first.set(setting, to: nil)
		#expect(first.get(setting) == nil)
		let second = service()
		migrate(setting, in: second)
		#expect(second.get(setting) == nil)
		#expect(second.value(setting).value == nil)
	}

	@Test func oldNilIsKept() {
		local.values["old"] = Data("null".utf8)
		let setting: SettingsService.Setting<Int?> = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(service.get(setting) == nil)
	}

	// MARK: Without a usable value

	@Test func defaultIsNotStored() {
		let setting = migrated(("new", .ubiquitous), from: [("old", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		for access in Access.allCases { #expect(read(setting, access, in: service) == 1) }
		#expect(local.values.isEmpty)
		#expect(cloud.values.isEmpty)
	}

	@Test func unreadableOldValue() {
		local.values["old"] = Data("broken".utf8)
		let setting = migrated(("new", .defaults), from: [("old", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		for access in Access.allCases { #expect(read(setting, access, in: service) == 1) }
	}

	@Test func oldScopeWithoutStore() {
		let setting = migrated(("new", .defaults), from: [("old", customScope)], default: 1)
		let service = service(custom: false)
		migrate(setting, in: service)
		for access in Access.allCases { #expect(read(setting, access, in: service) == 1) }
	}

	@Test func newScopeWithoutStore() {
		local.values["old"] = data(5)
		let setting = migrated(("new", customScope), from: [("old", .defaults)], default: 1)
		let service = service(custom: false)
		migrate(setting, in: service)
		for access in Access.allCases { _ = read(setting, access, in: service) }
		service.set(setting, to: 9)
		#expect(local.values["old"] == data(5))
	}

	// MARK: iCloud

	/// Compare with the documentation of the solution when it fails: it can state which one wins.
	@Test func remoteNewValueArrivesLater() async throws {
		local.values["key"] = data(5)
		let setting = migrated(("key", .ubiquitous), from: [("key", .defaults)], default: 1)
		let service = service()
		migrate(setting, in: service)
		let value = service.value(setting)
		#expect(value.value == 5)
		// Shows whether the old value was written to iCloud, where it can replace the one of another device.
		#expect(cloud.values["key"] == nil)
		cloud.values["key"] = data(7)
		try await remoteChange()
		#expect(value.value == 7)
		#expect(service.get(setting) == 7)
	}

	@Test func remoteOldValueArrivesLater() async throws {
		let setting = migrated(("key", .defaults), from: [("key", .ubiquitous)], default: 1)
		let service = service()
		migrate(setting, in: service)
		let value = service.value(setting)
		var published: Int?
		let subscription = service.publisher(setting).sink { new in published = new }
		#expect(value.value == 1)
		cloud.values["key"] = data(5)
		try await remoteChange()
		#expect(service.get(setting) == 5)
		#expect(value.value == 5)
		#expect(published == 5)
		subscription.cancel()
	}

	@Test func remoteOldValueDoesNotReplaceNewOne() async throws {
		let setting = migrated(("key", .defaults), from: [("key", .ubiquitous)], default: 1)
		let service = service()
		migrate(setting, in: service)
		let value = service.value(setting)
		service.set(setting, to: 9)
		cloud.values["key"] = data(5)
		try await remoteChange()
		#expect(service.get(setting) == 9)
		#expect(value.value == 9)
	}

	@Test func oldCloudValueStaysForOtherDevices() {
		cloud.values["key"] = data(5)
		let setting = migrated(("key", .defaults), from: [("key", .ubiquitous)], default: 1)
		let service = service()
		migrate(setting, in: service)
		#expect(service.get(setting) == 5)
		service.set(setting, to: 9)
		#expect(cloud.values["key"] == data(5))
	}

	// MARK: Unchanged settings

	@Test func plainSetting() {
		let setting = SettingsService.Setting<Int>("plain", in: .defaults, default: 1)
		let service = service()
		let value = service.value(setting)
		#expect(service.get(setting) == 1)
		service.set(setting, to: 2)
		#expect(service.get(setting) == 2)
		#expect(value.value == 2)
		#expect(local.values == ["plain": data(2)])
	}
}
