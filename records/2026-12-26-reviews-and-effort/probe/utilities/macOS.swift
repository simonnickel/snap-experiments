import SwiftUI
import AppKit
import SnapCore
let app = NSApplication.shared; app.setActivationPolicy(.accessory)
func spin(_ s: Double) { RunLoop.main.run(until: Date().addingTimeInterval(s)) }
func h<V: View>(_ v: V) -> CGFloat { let c = NSHostingController(rootView: v); let w = NSWindow(contentViewController: c); w.setFrameOrigin(NSPoint(x: -5000, y: -5000)); w.orderBack(nil); spin(0.3); let r = c.sizeThatFits(in: CGSize(width: 300, height: 5000)).height; w.orderOut(nil); return r }
func g<V: View>(_ e: Bool, @ViewBuilder _ v: @escaping () -> V) -> some View { DisclosureGroup("A", isExpanded: .constant(e), content: v) }
print("collapsed", h(g(false) { EmptyView() }))
print("empty", h(g(true) { EmptyView() }))
print("emptyAny", h(g(true) { AnyView(EmptyView().frame(width: 0, height: 0)) }))
print("noSpace", h(g(true) { EmptyNoSpaceView() }))
print("text", h(g(true) { Text("x") }))
for (n, ch) in [("tall", 3000.0), ("short", 50.0)] {
  let v = ScrollViewWithBottomView { Rectangle().fill(.blue).frame(height: ch) } bottom: { Text("Bottom").frame(maxWidth: .infinity).frame(height: 80) } bottomBackground: { Rectangle().fill(Color(red: 0, green: 1, blue: 0)) }
  let c = NSHostingView(rootView: v.frame(width: 300, height: 400)); c.frame = NSRect(x: 0, y: 0, width: 300, height: 400)
  let w = NSWindow(contentRect: c.frame, styleMask: [.titled], backing: .buffered, defer: false); w.contentView = c; w.setFrameOrigin(NSPoint(x: 50, y: 50)); w.orderBack(nil); spin(1.5)
  let r = c.bitmapImageRepForCachingDisplay(in: c.bounds)!; c.cacheDisplay(in: c.bounds, to: r)
  let s = r.pixelsWide / 300
  for y in [100, 340, 390] { print(n, "y", y, r.colorAt(x: 20 * s, y: y * s) as Any) }
  try! r.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "../mac-\(n).png")); w.orderOut(nil)
}
