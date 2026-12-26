import SwiftUI
import SnapCore
@main struct ProbeApp: App { var body: some Scene { WindowGroup { Root() } } }
let env = ProcessInfo.processInfo.environment
@MainActor func compactWindows() { for s in UIApplication.shared.connectedScenes { for w in (s as? UIWindowScene)?.windows ?? [] { w.traitOverrides.horizontalSizeClass = .compact } } }
struct Root: View {
	@State private var shown = false
	@State private var calls = 0
	@Environment(\.horizontalSizeClass) private var size
	var style: ModalPresentationStyle { ModalPresentationStyle(rawValue: env["STYLE"] ?? "") ?? .automaticFixed }
	var body: some View {
		VStack(spacing: 30) {
			Text("size=\(size == .compact ? "compact" : "regular")")
			Text("calls=\(calls)")
			Text("shown=\(shown ? 1 : 0)")
			Button("Open") { shown = true
				if env["AUTO"] != nil { DispatchQueue.main.asyncAfter(deadline: .now() + 2) { if env["AUTO"] == "plain" { shown = false } else { UIView.setAnimationsEnabled(false); shown = false; UIView.setAnimationsEnabled(true) } } } }
		}
		.modalPresentation(style: style, isPresented: $shown, onDismiss: { calls += 1 }) { VStack { Text("Modal"); Button("CloseBinding") { shown = false } } }
		.onAppear { DispatchQueue.main.asyncAfter(deadline: .now() + 0.5) { compactWindows(); if env["NOANIM"] != nil { UIView.setAnimationsEnabled(false) } } }
	}
}
