import SnapCore
import SwiftUI
@main struct ProbeApp: App { var body: some Scene { WindowGroup { Root() } } }
struct Measure: View { let name: String; let v: AnyView; @State var h: CGFloat = -1
  var body: some View { VStack(spacing: 0) { v.onGeometryChange(for: CGFloat.self) { $0.size.height } action: { h = $0 }
    Text("\(name)=\(h.description)").accessibilityIdentifier(name).font(.caption) } } }
struct Root: View {
  @State var a = 0; @State var b = 0; @State var c = 0; @State var t1 = false; @State var t2 = false; @State var p = 0; @State var n = 0; @State var tall = true
  let mode = ProcessInfo.processInfo.environment["MODE"] ?? "list"
  func opts() -> some View { ForEach(0..<3, id: \.self) { Text("Option\($0)").tag($0) } }
  var body: some View {
    switch mode {
    case "list": List {
      PickerTapable(style: .menu, selection: $a, content: { opts() }, label: { Text("LabelTapMenu") })
      PickerTapable(selection: $b, content: { opts() }, label: { Text("LabelTapAuto") })
      Picker(selection: $c, content: { opts() }, label: { Text("LabelPlainMenu") }).pickerStyle(.menu)
      Picker(selection: $p, content: { opts() }, label: { Text("LabelPlainAuto") })
      PickerTapable(style: .navigationLink, selection: $n, content: { opts() }, label: { Text("LabelTapNav") })
      Toggle(isOn: $t1) { Text("LabelPlainToggle") }
      ToggleTapable(isOn: $t2) { Text("LabelTapToggle") }
      Text("plain=\(t1.description)").accessibilityIdentifier("plain")
      Text("tapable=\(t2.description)").accessibilityIdentifier("tapable")
    }
    case "groups": VStack {
      Measure(name: "collapsed", v: AnyView(DisclosureGroup("A", isExpanded: .constant(false)) { EmptyView() }))
      Measure(name: "empty", v: AnyView(DisclosureGroup("A", isExpanded: .constant(true)) { EmptyView() }))
      Measure(name: "emptyFrame", v: AnyView(DisclosureGroup("A", isExpanded: .constant(true)) { AnyView(EmptyView().frame(width: 0, height: 0)) }))
      Measure(name: "emptyAny", v: AnyView(DisclosureGroup("A", isExpanded: .constant(true)) { AnyView(EmptyView()) }))
      Measure(name: "noSpace", v: AnyView(DisclosureGroup("A", isExpanded: .constant(true)) { EmptyNoSpaceView() }))
      Measure(name: "noSpaceAny", v: AnyView(DisclosureGroup("A", isExpanded: .constant(true)) { AnyView(EmptyNoSpaceView()) }))
      Measure(name: "text", v: AnyView(DisclosureGroup("A", isExpanded: .constant(true)) { Text("x") }))
      Measure(name: "vstackEmpty", v: AnyView(VStack(spacing: 10) { Text("1"); EmptyView().frame(width: 0, height: 0); Text("2") }))
      Measure(name: "vstackNone", v: AnyView(VStack(spacing: 10) { Text("1"); Text("2") }))
      Measure(name: "vstackNoSpace", v: AnyView(VStack(spacing: 10) { Text("1"); EmptyNoSpaceView(); Text("2") }))
    }
    default: ScrollViewWithBottomView {
        Rectangle().fill(.blue).frame(height: mode == "tall" ? 3000 : 50)
      } bottom: { Text("Bottom").frame(maxWidth: .infinity).frame(height: 80) } bottomBackground: { Rectangle().fill(.green) }
    }
  }
}
