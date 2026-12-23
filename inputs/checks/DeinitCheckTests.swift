import Testing
import SnapDependencies
final class HDeinit: Sendable { deinit { _ = get(\.hInner) } }
extension Dependencies { var hDeinit: HDeinit { HDeinit() }; var hX: HBox { HBox("default") } }
@Suite(.serialized) struct DeinitCheck {
    @Test func scopeEnd() { Dependencies.withOverride(\.hX, with: { HBox("o") }) { _ = get(\.hDeinit) }; #expect(get(\.hX).v == "default") }
}
