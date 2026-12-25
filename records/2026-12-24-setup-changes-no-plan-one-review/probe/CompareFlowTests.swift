// One test per problem. Each states the behavior a user would expect, so a FAILED test means the problem is PRESENT.
// Tests of the suite CompareFlowControl are controls that every solution should pass.
import SnapStyleViews
import SwiftUI
import Testing

private final class Record { var size: CGSize = .zero; var frames: [Int: CGRect] = [:] }

private struct Result {
    let size: CGSize
    let frames: [CGRect]
    var bottom: CGFloat { frames.map(\.maxY).max() ?? 0 }
    var top: CGFloat { frames.map(\.minY).min() ?? 0 }
    /// Placed on another number of lines than measured.
    var mismatch: Bool { abs(bottom - size.height) > 1 }
}

/// Sizes and places its content with exactly this proposal, at an exact x offset.
private struct Proposer: Layout {
    var width: CGFloat?
    var x: CGFloat = 0
    var reproposeReported = false
    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let size = subviews[0].sizeThatFits(.init(width: width, height: nil))
        return .init(width: size.width + x, height: size.height)
    }
    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        var final = ProposedViewSize(width: width, height: nil)
        if reproposeReported { final = .init(subviews[0].sizeThatFits(final)) }
        subviews[0].place(at: .init(x: bounds.minX + x, y: bounds.minY), proposal: final)
    }
}

@MainActor
private func render(
    _ sizes: [CGSize], h: CGFloat? = 10, v: CGFloat? = 5, wrap: (AnyView) -> AnyView
) -> Result {
    let record = Record()
    let flow = StyleFlowLayout(spacingH: h.map(Double.init), spacingV: v.map(Double.init)) {
        ForEach(sizes.indices, id: \.self) { index in
            Color.red.frame(width: sizes[index].width, height: sizes[index].height)
                .onGeometryChange(for: CGRect.self) { $0.frame(in: .named("flow")) } action: { record.frames[index] = $0 }
        }
    }
    .onGeometryChange(for: CGSize.self) { $0.size } action: { record.size = $0 }
    .coordinateSpace(.named("flow"))
    let renderer = ImageRenderer(content: wrap(AnyView(flow)))
    renderer.scale = 3
    _ = renderer.cgImage
    return Result(size: record.size, frames: sizes.indices.compactMap { record.frames[$0] })
}

@MainActor
private func render(widths: [CGFloat], h: CGFloat? = 10, v: CGFloat? = 5, in width: CGFloat?, x: CGFloat = 0, repropose: Bool = false) -> Result {
    render(widths.map { .init(width: $0, height: 20) }, h: h, v: v) { flow in
        AnyView(Proposer(width: width, x: x, reproposeReported: repropose) { flow })
    }
}

/// Deterministic sets of 2 to 5 widths in thirds of a point.
private func widthSets(_ count: Int) -> [[CGFloat]] {
    var state: UInt64 = 42
    func next(_ n: UInt64) -> UInt64 { state = state &* 6364136223846793005 &+ 1442695040888963407; return (state >> 33) % n }
    return (0..<count).map { _ in (0..<(2 + next(4))).map { _ in CGFloat(30 + next(250)) / 3 } }
}

private func note(_ id: String, _ text: String) { print("NOTE \(id): \(text)") }

@MainActor @Suite(.serialized)
struct CompareFlowTests {

    @Test(arguments: [91, 95, 100] as [CGFloat]) func P01_firstItemFillsWidth(width: CGFloat) {
        let result = render(widths: [width, 30], in: 100)
        note("P01", "\(width): y \(result.top), bottom \(result.bottom), height \(result.size.height)")
        #expect(result.top == 0 && result.bottom == 45 && result.size.height == 45)
    }

    @Test func P02_firstItemTooWide() {
        let result = render(widths: [120, 30], in: 100)
        note("P02", "y \(result.top), bottom \(result.bottom), height \(result.size.height)")
        #expect(result.top == 0 && result.bottom == 45 && result.size.height == 45)
    }

    @Test func P03_firstItemWithoutProposedWidth() {
        let result = render(widths: [50], in: nil)
        note("P03", "y \(result.top), height \(result.size.height)")
        #expect(result.top == 0 && result.size.height == 20)
    }

    /// Exact fit, with the sum in the order of `sizeThatFits` of the start commit, away from x = 0.
    @Test func P04_roundingAtOffset() {
        var bad = 0, example = ""
        for (n, set) in widthSets(400).enumerated() {
            let sum = set.dropFirst().reduce(set[0]) { $0 + ($1 + 8) }
            let x = CGFloat(n % 100 + 1) / 3
            let result = render(widths: set, h: 8, in: sum, x: x)
            if result.mismatch { bad += 1; example = "\(set) x \(x) height \(result.size.height) bottom \(result.bottom)" }
        }
        note("P04", "\(bad)/400 \(example)")
        #expect(bad == 0)
    }

    /// The same at x = 0.
    @Test func P05_roundingAtOrigin() {
        var bad = 0, example = ""
        for set in widthSets(400) {
            let sum = set.dropFirst().reduce(set[0]) { $0 + ($1 + 8) }
            let result = render(widths: set, h: 8, in: sum)
            if result.mismatch { bad += 1; example = "\(set) height \(result.size.height) bottom \(result.bottom)" }
        }
        note("P05", "\(bad)/400 \(example)")
        #expect(bad == 0)
    }

    /// Placed with the size the layout reported itself, as `ImageRenderer` does with its content.
    @Test func P06_placedWithReportedSize() {
        var bad = 0, example = ""
        for set in widthSets(400) {
            let result = render(widths: set, h: 8, in: 1000, repropose: true)
            if result.mismatch { bad += 1; example = "\(set) height \(result.size.height) bottom \(result.bottom)" }
        }
        note("P06", "\(bad)/400 \(example)")
        #expect(bad == 0)
    }

    /// The same situation with SwiftUI containers only.
    @Test func P04b_roundingInFrameWithPadding() {
        var bad = 0
        for (n, set) in widthSets(400).enumerated() {
            let sum = set.dropFirst().reduce(set[0]) { $0 + ($1 + 8) }
            let result = render(set.map { .init(width: $0, height: 20) }, h: 8) { flow in
                AnyView(flow.frame(width: sum, alignment: .topLeading).padding(.leading, CGFloat(n % 100 + 1) / 3))
            }
            if result.mismatch { bad += 1 }
        }
        note("P04b", "\(bad)/400")
        #expect(bad == 0)
    }

    /// A width a caller computes as sum of widths plus spacings. Measured and placed the same, but wrapped although it fits.
    @Test func P07_exactFitWrapsByRounding() {
        var bad = 0, example = ""
        for set in widthSets(400) {
            let sum = set.reduce(0, +) + 8 * CGFloat(set.count - 1)
            let result = render(widths: set, h: 8, in: sum)
            if result.size.height > 21 { bad += 1; example = "\(set)" }
        }
        note("P07", "\(bad)/400 \(example)")
        #expect(bad == 0)
    }

    /// The same with the width summed up from left to right, `w0 + spacing + w1 + ...`.
    @Test func P07b_exactFitWrapsSummedLeftToRight() {
        var bad = 0
        for set in widthSets(400) {
            let sum = set.dropFirst().reduce(set[0]) { $0 + 8 + $1 }
            if render(widths: set, h: 8, in: sum).size.height > 21 { bad += 1 }
        }
        note("P07b", "\(bad)/400")
        #expect(bad == 0)
    }

    @Test func P08_unspecifiedWidthIsOneLine() {
        let items = [30, 50, 40].map { CGSize(width: $0, height: 20) }
        let fixed = render(items) { AnyView($0.fixedSize()) }
        let scroll = render(items) { flow in AnyView(ScrollView(.horizontal) { flow }.frame(width: 300, height: 100)) }
        note("P08", "fixedSize \(fixed.size), ScrollView \(scroll.size)")
        #expect(fixed.size == CGSize(width: 140, height: 20))
    }

    @Test func P09_longTextIsLimitedToWidth() {
        let record = Record()
        let view = StyleFlowLayout(spacingH: 10, spacingV: 5) {
            Text("A long text that does not fit into the width of the layout at all")
                .onGeometryChange(for: CGSize.self) { $0.size } action: { record.size = $0 }
        }.frame(width: 100)
        _ = ImageRenderer(content: view).cgImage
        note("P09", "text \(record.size)")
        #expect(record.size.width <= 100)
    }

    @Test func P10_emptyFirstItemTakesNoLine() {
        let result = render([.zero, .init(width: 100, height: 20)]) { flow in AnyView(Proposer(width: 100) { flow }) }
        note("P10", "second item y \(result.frames[1].minY), height \(result.size.height)")
        #expect(result.frames[1].minY == 0)
    }

    /// A too wide item makes the reported width larger than the proposed one. Placed with it, as by `ImageRenderer.proposedSize`, other items share a line.
    @Test func C8_reportedWidthLargerThanProposed() {
        let own = render(widths: [40, 60, 110], in: 100, repropose: true)
        let record = Record()
        let renderer = ImageRenderer(content: StyleFlowLayout(spacingH: 10, spacingV: 5) {
            ForEach([40, 60, 110] as [CGFloat], id: \.self) { width in
                Color.red.frame(width: width, height: 20)
                    .onGeometryChange(for: CGRect.self) { $0.frame(in: .named("flow")) } action: { record.frames[Int(width)] = $0 }
            }
        }.onGeometryChange(for: CGSize.self) { $0.size } action: { record.size = $0 }.coordinateSpace(.named("flow")))
        renderer.proposedSize = .init(width: 100, height: nil)
        _ = renderer.cgImage
        note("C8", "height \(own.size.height), bottom \(own.bottom). ImageRenderer: height \(record.size.height), bottom \(record.frames.values.map(\.maxY).max() ?? 0)")
        #expect(!own.mismatch)
    }
}

@MainActor @Suite(.serialized)
struct CompareFlowControl {

    @Test func C1_mixedHeightsAndWidth() {
        let result = render([.init(width: 30, height: 40), .init(width: 50, height: 20), .init(width: 60, height: 10)]) { flow in AnyView(Proposer(width: 100) { flow }) }
        #expect(result.frames.map(\.origin) == [.init(x: 0, y: 0), .init(x: 40, y: 0), .init(x: 0, y: 45)])
        #expect(result.size == CGSize(width: 90, height: 55))
    }

    @Test func C2_offsetInBothDirections() {
        let result = render([30, 50, 60].map { .init(width: $0, height: 20) }) { AnyView($0.frame(width: 100, alignment: .topLeading).padding(.top, 40).padding(.leading, 7)) }
        #expect(result.frames.map(\.origin) == [.init(x: 0, y: 0), .init(x: 40, y: 0), .init(x: 0, y: 25)])
    }

    @Test func C3_noSpacing() {
        let result = render([50, 50, 60].map { .init(width: $0, height: 20) }, h: nil, v: nil) { AnyView($0.frame(width: 100, alignment: .topLeading)) }
        #expect(result.frames.map(\.origin) == [.init(x: 0, y: 0), .init(x: 50, y: 0), .init(x: 0, y: 20)])
    }

    @Test func C4_noItems() {
        #expect(render([]) { AnyView($0.frame(width: 100)) }.size == .zero)
    }

    @Test func C5_rightToLeft() {
        let result = render([30, 60, 100].map { .init(width: $0, height: 20) }) { AnyView($0.frame(width: 100).environment(\.layoutDirection, .rightToLeft)) }
        #expect(result.frames.map(\.minX) == [70, 0, 0] && result.frames.map(\.minY) == [0, 0, 25])
    }

    @Test func C6_laterItemTooWide() {
        let result = render(widths: [30, 120, 30], in: 100)
        #expect(result.frames.map(\.minY) == [0, 25, 50] && result.size == CGSize(width: 120, height: 70))
    }

    /// Any width, also not an exact fit: the size matches the placement and the first item is at the top.
    @Test func C7_randomWidths() {
        for (n, set) in widthSets(300).enumerated() {
            let result = render(widths: set, h: 8, in: CGFloat(60 + n) + 0.123, x: CGFloat(n % 50) / 3)
            #expect(!result.mismatch && result.top == 0, "\(set) \(n)")
        }
    }
}
