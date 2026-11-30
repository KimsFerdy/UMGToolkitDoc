# Segmented Arc Gauge

**Health, shield and stamina as rings in one dial, stacked for you.**

![Segmented Arc Gauge](../docs-assets/segmented-arc-gauge.gif)

You list rings with a thickness each, and the gauge stacks them outward from **Innermost Radius** with a **Ring Gap** between them. Add or remove one and the rest restack. Each ring has its own percent, pips and brushes.

**Good for:**

* Boss and player HUD dials
* Mech or vehicle status rings
* Any "several values in one circle" display

## Set It Up

1. Drag **Segmented Arc Gauge** from the palette.
2. Add entries to **Rings**, innermost first. Set each one's **Thickness** and brushes.
3. Set **Innermost Radius** and **Ring Gap**.
4. At runtime call **Set Ring Percent** (Ring Index, Percent).

## Tips & Gotchas

* Always change rings with **Add Ring** / **Remove Ring** / **Set Rings** at runtime, never with a raw array node. The widget needs to refresh its brushes.
* **On Ring Segment Reached** gives you the ring and the pip that just filled.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Rings` | Array of UMGGrouperArcGaugeRing |  | The gauge's rings, innermost first - ring 0 starts at InnermostRadius, each later ring stacks immediately outside the previous one's outer edge plus RingGap. |
| `Innermost Radius` | Float | `60` | Distance from this widget's own center to ring 0's inner edge, in pixels. |
| `Ring Gap` | Float | `4` | Gap between one ring's outer edge and the next ring's inner edge, in pixels. |
| `Start Angle` | Float | `-90` | Angle every ring's Percent=0 starts from, in degrees (standard screen-space convention, Y-down). Shared by every ring - a concentric gauge is expected to read the same direction across all its rings. |
| `Sweep Angle` | Float | `360` | Total angle every ring's FULL bar (Percent=1) covers, in degrees. 360 = a full circle, less = a partial/speedometer-style arc. Shared by every ring. |
| `Clockwise` | Boolean | `true` | If true, every ring's fill proceeds clockwise from StartAngle; if false, counter-clockwise. Shared by every ring. |
| `Arc Resolution` | Integer | `12` | How many straight-line segments approximate each ring's curve. Shared by every ring - see ArcResolution for the same meaning, including its own low-value safety floor. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Ring Last Reached Segment Index(Integer Ring Index)` | Integer | Highest segment index currently fully lit on the ring at RingIndex - INDEX_NONE if none, or if RingIndex is out of range. *(pure)* |
| `Get Ring Count()` | Integer | How many entries Rings currently has. *(pure)* |
| `Set Ring Percent(Integer Ring Index, Float New Percent)` |  | Runtime setter for one ring's Percent - the one you'll actually call every frame/tick for a live gauge (e.g. SetRingPercent(0, Health / MaxHealth)). Necessary because a plain Blueprint "Set" on a BlueprintReadWrite UPROPERTY only writes memory, it doesn't push to the already- built Slate widgets - see every other runtime setter in this module for the same reason. Also the only place OnRingSegmentReached ever fires from. No-ops on an out-of-range RingIndex. |
| `Set Ring Fill Brush(Integer Ring Index, Slate Brush New Fill Brush)` |  | Runtime setter for one ring's FillBrush - useful for state-driven recoloring (e.g. a health ring turning red at low values). No-ops on an out-of-range RingIndex. |
| `Set Ring Track Brush(Integer Ring Index, Slate Brush New Track Brush)` |  | Runtime setter for one ring's TrackBrush. No-ops on an out-of-range RingIndex. |
| `Set Rings(Array of UMGGrouperArcGaugeRing New Rings)` |  |  |
| `Add Ring(UMGGrouperArcGaugeRing New Ring)` | Integer | Appends NewRing to Rings and rebuilds - returns its index. |
| `Remove Ring(Integer Ring Index)` |  | Removes the ring at RingIndex and rebuilds - every ring outside it re-stacks inward to close the gap. No-ops on an out-of-range RingIndex. Shifts every later ring's index down by one - don't reuse a cached RingIndex across a removal without re-checking it. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Ring Segment Reached` | `Ring Index` (Integer), `Segment Index` (Integer) | Fires once for each segment SetRingPercent's new value fully lights on a given ring that the old value hadn't - same per-ring semantics as OnSegmentReached, just index-scoped by which ring. |

### Data Types

#### UMGGrouperArcGaugeRing

One ring of a Segmented Arc Gauge - see Rings.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Track Brush` | Slate Brush |  | Background band brush, drawn across the full sweep regardless of Percent. Ignored entirely if bShowTrack is false. |
| `Fill Brush` | Slate Brush |  | Percent-driven band brush. |
| `Show Track` | Boolean | `true` | Whether this ring's Track band draws at all. |
| `Thickness` | Float | `20` | This ring's own band thickness, in pixels - drives the gauge's automatic radius stacking (see InnermostRadius/RingGap), not an absolute radius itself. |
| `Percent` | Float | `0` | How much of this ring is filled, 0-1. Call SetRingPercent at runtime instead of editing this directly - see that function for why. |
| `Segment Count` | Integer | `1` | Same meaning as SegmentCount, scoped to this one ring. |
| `Segment Gap Degrees` | Float | `0` | Same meaning as SegmentGapDegrees, scoped to this one ring. |

## See Also

* [Radial Progress Bar](../progress/radial-progress-bar.md)
