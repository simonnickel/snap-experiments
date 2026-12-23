import AppKit
import SwiftUI
import Testing
import SnapStyleViews

@MainActor final class Box { var frames: [Int: CGRect] = [:] }

@MainActor func measure(_ items: [CGSize], width: CGFloat?, h: Double? = 10, v: Double? = 20) -> (layout: CGRect, items: [CGRect]) {
    let box = Box()
    let layout = StyleFlowLayout(spacingH: h, spacingV: v) {
        ForEach(items.indices, id: \.self) { i in
            Color.red.frame(width: items[i].width, height: items[i].height)
                .background(GeometryReader { p in let f = p.frame(in: .named("root")); Color.clear.onAppear { box.frames[i] = f } })
        }
    }
    .background(GeometryReader { p in let f = p.frame(in: .named("root")); Color.clear.onAppear { box.frames[-1] = f } })
    let root = Group {
        if let width { layout.frame(width: width, alignment: .topLeading) } else { layout.fixedSize() }
    }
    .frame(width: 1000, height: 1000, alignment: .topLeading)
    .coordinateSpace(name: "root")
    let host = NSHostingView(rootView: root)
    let window = NSWindow(contentRect: .init(x: 0, y: 0, width: 1000, height: 1000), styleMask: .borderless, backing: .buffered, defer: false)
    window.contentView = host
    host.layoutSubtreeIfNeeded()
    RunLoop.main.run(until: Date().addingTimeInterval(0.05))
    return (box.frames[-1] ?? .null, items.indices.map { box.frames[$0] ?? .null })
}
func s(_ w: CGFloat, _ h: CGFloat = 50) -> CGSize { .init(width: w, height: h) }

@MainActor @Suite(.serialized) struct FlowCheck {
    @Test(arguments: [200, 100, 60] as [CGFloat]) func singleAtTop(width: CGFloat) {
        let m = measure([s(100)], width: width)
        #expect(m.items[0].minY == 0); #expect(m.items[0].minX == 0)
        #expect(m.layout.size == s(100), "reported \(m.layout.size)")
    }
    @Test(arguments: [("one", [s(50), s(50)], 200), ("several", [s(50), s(50, 30), s(50), s(80)], 120), ("firstWide", [s(150), s(50), s(50)], 120), ("midWide", [s(50), s(150), s(50)], 120)] as [(String, [CGSize], CGFloat)])
    func encloses(name: String, items: [CGSize], width: CGFloat) {
        let m = measure(items, width: width)
        let union = m.items.reduce(CGRect.null) { $0.union($1) }
        #expect(m.layout == union, "\(name): layout \(m.layout) items \(union)")
    }
    @Test func exactFitStays() {
        let m = measure([s(50), s(50), s(50)], width: 110)
        #expect(m.items[1] == CGRect(x: 60, y: 0, width: 50, height: 50))
        #expect(m.items[2] == CGRect(x: 0, y: 70, width: 50, height: 50))
    }
    @Test func newLineSpacing() {
        let m = measure([s(50), s(50), s(50)], width: 100)
        #expect(m.items.map(\.minY) == [0, 70, 140]); #expect(m.items.map(\.minX) == [0, 0, 0])
    }
    @Test func almostFitWraps() { #expect(measure([s(50), s(50)], width: 109).items[1].minY == 70) }
    @Test func unspecified() {
        let m = measure([s(50), s(50, 30), s(50)], width: nil)
        let union = m.items.reduce(CGRect.null) { $0.union($1) }
        #expect(m.layout == union, "layout \(m.layout) items \(union)")
    }
    @Test func noSpacing() {
        let m = measure([s(50), s(50), s(50)], width: 100, h: nil, v: nil)
        #expect(m.items.map(\.minY) == [0, 0, 50])
    }
}
