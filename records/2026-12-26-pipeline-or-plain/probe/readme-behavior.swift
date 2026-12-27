// Tests the behavior of `modalPresentation` and other views of `snap-core` in an app on a simulator. The results are in `../comparison.md`.
// Built with `SnapCore` and `SnapFoundation` as static libraries, and started once without arguments and once with `two`.

import SwiftUI
import UIKit
import Combine
import SnapCore

@MainActor func wait(_ s: Double) async { try? await Task.sleep(for: .seconds(s)) }
nonisolated(unsafe) var logs: [String] = []
@MainActor func p(_ s: String) { print("PROBE " + s); fflush(stdout) }

@Observable @MainActor final class M {
  var open = false { didSet { p("  open -> \(open)") } }; var style: ModalPresentationStyle = .sheet
  var dismiss = 0; var ids: Set<UUID> = []; var contentAppear = 0; var contentGone = 0; var presenter = UUID(); var bottomID = UUID(); var hosts = 0
}
struct Presenter: View {
  let m: M; @State private var id = UUID()
  var body: some View { Text("P").onAppear { m.presenter = id }.onChange(of: id, initial: true) { m.presenter = id } }
}
struct Root: View {
  @Bindable var m: M
  var body: some View {
    Presenter(m: m).frame(maxWidth: .infinity, maxHeight: .infinity)
      .modalPresentation(style: m.style, isPresented: $m.open, onDismiss: { m.dismiss += 1 }) {
        Text("Modal").onAppear { m.contentAppear += 1 }.onDisappear { m.contentGone += 1 }
      }
  }
}
struct BottomField: View { let m: M; @State private var id = UUID(); var body: some View { Text("B").frame(height: 40).onAppear { m.bottomID = id } } }
struct Exp<C: View>: View { @State var e = true; let c: C; var body: some View { DisclosureGroup("t", isExpanded: $e) { c } } }
struct EnvRead: View { let tag: String; @Environment(\.enabled) var en; @Environment(\.controlState) var cs; @Environment(\.isEnabled) var ie
  var body: some View { Text("x").onAppear { p("env \(tag): enabled=\(en) controlState=\(cs) isEnabled=\(ie)") } } }

@MainActor func topPresented(_ w: UIWindow) -> String {
  var c = w.rootViewController; while let n = c?.presentedViewController { c = n }
  return c === w.rootViewController ? "none" : "presented" }

@MainActor func run(_ scene: UIWindowScene) async {
  let w = UIWindow(windowScene: scene); 
  func show<V: View>(_ v: V, compact: Bool? = nil) async { w.rootViewController = UIHostingController(rootView: v)
    if let compact { w.traitOverrides.horizontalSizeClass = compact ? .compact : .regular }
    w.makeKeyAndVisible(); await wait(0.8) }

  if CommandLine.arguments.contains("two") {
    let f = UIFont.preferredFont(for: .body, weight: .bold); p("font2 \(UIApplication.shared.preferredContentSizeCategory.rawValue) own=\(f.pointSize) system=\(UIFont.preferredFont(forTextStyle: .body).pointSize)")
    struct W: Encodable { let v: any Encodable; func encode(to e: Encoder) throws { try v.encode(to: e) } }
    let e = JSONEncoder(); for x in [Angle(radians: 0.5) as Any, UnitPoint.top as Any] { p("cast " + ((x as? any Encodable).map { String(data: try! e.encode(W(v: $0)), encoding: .utf8)! } ?? "nil")) }
    p("static " + String(data: try! e.encode(Angle(radians: 0.5)), encoding: .utf8)!)
    func sw(_ v: UIView) -> UISwitch? { (v as? UISwitch) ?? v.subviews.lazy.compactMap { sw($0) }.first }
    var sets = 0; let rej = Binding<Bool>(get: { false }, set: { _ in sets += 1 })
    for own in [true, false] { sets = 0; if own { await show(ToggleTapable(isOn: rej) { Text("a") }) } else { await show(Toggle(isOn: rej) { Text("a") }) }
      if let u = sw(w) { u.setOn(true, animated: false); u.sendActions(for: .valueChanged); u.sendActions(for: .primaryActionTriggered); await wait(0.6); p("reject own=\(own) sets=\(sets) shows=\(sw(w)?.isOn as Any)") } else { p("no switch") } }
    if UIDevice.current.userInterfaceIdiom == .pad { let m = M(); m.style = .automaticFixed; await show(Root(m: m), compact: false); m.open = true; await wait(1.2); w.traitOverrides.horizontalSizeClass = .compact; await wait(1.5)
      w.rootViewController?.dismiss(animated: false); await wait(1.2); p("resize then UIKit dismiss onDismiss=\(m.dismiss)") }
    p("DONE"); exit(0)
  }
  let pad = UIDevice.current.userInterfaceIdiom == .pad
  p("device \(pad ? "pad":"phone")")
  for style in ModalPresentationStyle.allCases { for compact in (pad ? [false,true] : [true]) {
    let m = M(); m.style = style; await show(Root(m: m), compact: compact)
    let p0 = m.presenter, a0 = m.contentAppear
    m.open = true; await wait(1.2); let pres = topPresented(w); let p1 = m.presenter, a1 = m.contentAppear
    m.open = false; await wait(1.2); let p2 = m.presenter, a2 = m.contentAppear; let d1 = m.dismiss
    // UIKit dismiss, stand-in for swipe
    m.open = true; await wait(1.2); w.rootViewController?.dismiss(animated: false); await wait(1.2)
    p("modal \(style.rawValue) compact=\(compact): shown=\(pres) appearBeforeOpen=\(a0) afterOpen=\(a1) afterClose=\(a2) stateLostOpen=\(p0 != p1) stateLostClose=\(p1 != p2) onDismissByBinding=\(d1) afterUIKitDismiss=\(m.dismiss - d1) open=\(m.open)")
  } }
  if pad { for style in [ModalPresentationStyle.automaticFixed, .inspector, .automaticDevice] { for first in [false, true] {
    let m = M(); m.style = style; await show(Root(m: m), compact: first)
    m.open = true; await wait(1.2); let p1 = m.presenter; let s1 = topPresented(w)
    w.traitOverrides.horizontalSizeClass = first ? .regular : .compact; await wait(1.5)
    p("resize \(style.rawValue) \(first ? "compact->regular":"regular->compact"): before=\(s1) after=\(topPresented(w)) stateLost=\(p1 != m.presenter) open=\(m.open) onDismiss=\(m.dismiss)")
  } }
    w.traitOverrides.remove(UITraitHorizontalSizeClass.self) }
  // bottom view
  for (tag,embed) in [("default",true),("off",false)] { let m = M()
    await show(ScrollViewWithBottomView(content: { Color.red.frame(height: 3000) }, bottom: { BottomField(m: m) }, bottomBackground: { Color.blue }, embedBottomOnOverflowWithKeyboard: embed))
    let b0 = m.bottomID; NotificationCenter.default.post(name: UIResponder.keyboardWillShowNotification, object: nil); await wait(1)
    let b1 = m.bottomID; NotificationCenter.default.post(name: UIResponder.keyboardWillHideNotification, object: nil); await wait(1)
    p("bottom \(tag): lostOnShow=\(b0 != b1) lostOnHide=\(b1 != m.bottomID)") }
  // overflow
  for (n,s) in [("wide",CGSize(width: 3000,height: 50)),("tall",CGSize(width: 50,height: 3000))] { var o = false
    await show(ScrollViewWith(hasOverflow: Binding(get: { o }, set: { o = $0 })) { Color.red.frame(width: s.width, height: s.height) }); p("overflow \(n): \(o)") }
  // size key
  func key<A: View>(_ n: String, _ a: A) async { var r = CGSize(width: -1, height: -1)
    await show(VStack { Text("measure").background(GeometryReader { g in Color.clear.preference(key: GeometryViewSizeKey.self, value: g.size) }); a }.onPreferenceChange(GeometryViewSizeKey.self) { v in MainActor.assumeIsolated { r = v } }); p("sizekey + \(n): \(r)") }
  await key("nothing", EmptyView()); await key("Text", Text("a")); await key("Button", Button("a") {}); await key("List", List { Text("a") }); await key("TextField", TextField("a", text: .constant(""))); await key("ScrollView", ScrollView { Text("a") }); await key("Toggle", Toggle("a", isOn: .constant(true)))
  await show(EnvRead(tag: "enabled(true) in enabled(false)").enabled(true).enabled(false)); await show(EnvRead(tag: "disabled(true)").disabled(true)); await show(EnvRead(tag: "enabled(false)").enabled(false)); await show(EnvRead(tag:"controlState(.disabled)").controlState(.disabled))
  // reload
  let m = M(); await show(BottomField(m: m).onAppear { m.contentAppear += 1 }.modifier(ReloadOnAppearModifier())); p("reload onAppear calls: \(m.contentAppear)")
  // fonts
  for c in [UIContentSizeCategory.extraSmall, .large, .extraLarge, .accessibilityExtraLarge, .accessibilityExtraExtraExtraLarge] { UITraitCollection(preferredContentSizeCategory: c).performAsCurrent {
      p("font \(c.rawValue): body system \(UIFont.preferredFont(forTextStyle: .body, compatibleWith: UITraitCollection.current).pointSize)") } }
  let f = UIFont.preferredFont(for: .body, weight: .bold); p("font now category=\(UIApplication.shared.preferredContentSizeCategory.rawValue) own=\(f.pointSize) system=\(UIFont.preferredFont(forTextStyle: .body).pointSize) name=\(f.fontName)")
  let l1 = UILabel(); l1.text = "a"; l1.font = .preferredFont(for: .headline, weight: .bold, design: .serif); let l2 = UILabel(); l2.font = l1.font; l2.adjustsFontForContentSizeCategory = true
  let vc = UIViewController(); vc.view.addSubview(l1); vc.view.addSubview(l2); w.rootViewController = vc; await wait(0.3); let b = (l1.font.pointSize, l2.font.pointSize)
  w.traitOverrides.preferredContentSizeCategory = .accessibilityExtraLarge; await wait(0.8); p("label sample before=\(b) after: asSample=\(l1.font.pointSize) withAdjusts=\(l2.font.pointSize)")
  p("DONE"); exit(0)
}
class Scene: UIResponder, UIWindowSceneDelegate { func scene(_ s: UIScene, willConnectTo: UISceneSession, options: UIScene.ConnectionOptions) { let s = s as! UIWindowScene; Task { await run(s) } } }
class App: UIResponder, UIApplicationDelegate { func application(_ a: UIApplication, configurationForConnecting s: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration { let c = UISceneConfiguration(name: nil, sessionRole: s.role); c.delegateClass = Scene.self; return c } }
UIApplicationMain(CommandLine.argc, CommandLine.unsafeArgv, nil, NSStringFromClass(App.self))
