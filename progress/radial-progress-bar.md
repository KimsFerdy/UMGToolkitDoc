# Radial Progress Bar

**A ring or arc gauge with an optional split into pips.**

![Radial Progress Bar](../docs-assets/radial-progress.gif)

A track band plus a fill band, both brushes, so either can be a material. Set **Segment Count** above 1 and the fill splits into pips, with the current pip filling smoothly.

**Good for:**

* Health, stamina and cooldown rings
* Speedometers (use a partial Sweep Angle)
* Chemistry or rating meters

## Set It Up

1. Drag **Radial Progress Bar** from the palette.
2. Set **Track Brush** and **Fill Brush**.
3. Set **Inner Radius** and **Outer Radius** for the band thickness.
4. Set **Sweep Angle** (`360` for a ring) and **Start Angle** (`-90` starts at the top).
5. Drive it with **Set Percent** (0 to 1).

## Tips & Gotchas

* **On Segment Reached** fires each time a pip fills. Play a tick sound on it.
* Need several rings stacked? [Segmented Arc Gauge](segmented-arc-gauge.md) does the radius math for you.
* At runtime use **Set Percent**, not a plain Set. See [Core Concepts](../getting-started/core-concepts.md).
* Swap colors at runtime (say red at low health) with **Set Fill Brush**.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Track Brush` | Slate Brush |  | Brush for the always-visible background band, drawn across the full SweepAngle regardless of Percent. Ignored entirely if bShowTrack is false. |
| `Fill Brush` | Slate Brush |  | Brush for the Percent-driven band. |
| `Show Track` | Boolean | `true` | Whether the background Track band draws at all. |
| `Inner Radius` | Float | `100` | Distance from this widget's own center to the band's inner edge, in pixels. Absolute - there's no owning ring for this to be relative to (contrast InnerRadius). |
| `Outer Radius` | Float | `140` | Distance from this widget's own center to the band's outer edge, in pixels. Should fit within roughly half this widget's own allotted area to avoid clipping. |
| `Start Angle` | Float | `-90` | Angle Percent=0 starts from, in degrees (standard screen-space convention, Y-down - see StartAngle). Defaults to -90 (straight up / 12 o'clock), a more useful gauge default than Circular Panel's neutral 0. |
| `Sweep Angle` | Float | `360` | Total angle the FULL bar (Percent=1) covers, in degrees. 360 = full circle, less = a partial/speedometer-style arc. |
| `Clockwise` | Boolean | `true` | If true, the fill proceeds clockwise from StartAngle; if false, counter-clockwise. |
| `Percent` | Float | `0` | How much of the bar is filled, 0-1. Call SetPercent at runtime instead of a plain Blueprint "Set" - see SetPercent, which is also what fires OnSegmentReached. |
| `Segment Count` | Integer | `1` | 1 (the default) draws a single smooth continuous fill arc. Greater than 1 splits the fill into that many discrete "pip" arcs (e.g. a 5-notch stamina wheel) separated by SegmentGapDegrees, with the currently-filling pip itself filling smoothly - both looks are the exact same underlying algorithm (see UpdateSegmentVisuals), not two separate code paths. |
| `Segment Gap Degrees` | Float | `0` | Angular gap between adjacent segments, in degrees - same clamp-to-step/symmetric-shrink convention as WedgeMarginDegrees. Irrelevant when SegmentCount is 1. |
| `Arc Resolution` | Integer | `12` | How many straight-line segments approximate each arc's curve. Low values (3-4) read as visibly faceted/blocky; high values (16+) read as smooth. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Last Reached Segment Index()` | Integer | Highest segment index currently fully lit - INDEX_NONE if none (Percent hasn't reached the first segment's threshold yet). *(pure)* |
| `Set Percent(Float New Percent)` |  | Runtime setter for Percent - the one you'll actually call every frame/tick for a live gauge. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widgets, so the change would silently not appear. Also the only place OnSegmentReached ever fires from - see that property's own comment. |
| `Set Fill Brush(Slate Brush New Fill Brush)` |  | Runtime setter for FillBrush - see SetPercent for why this exists. Useful for state-driven recoloring (e.g. a health bar turning red at low values). |
| `Set Track Brush(Slate Brush New Track Brush)` |  | Runtime setter for TrackBrush - see SetPercent for why this exists. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Segment Reached` | `Segment Index` (Integer) | Fires once for each segment SetPercent's new value fully lights that the old value hadn't - attach a sound/flash/whatever here (e.g. a stamina-wheel tick, an XP-bar ding). With SegmentCount at its default of 1, this just fires once, when Percent reaches 1 (fully filled) - same underlying mechanism, no special-casing for the continuous-fill case. Only fires from SetPercent, never from a Designer edit to Percent or from SynchronizeProperties generally (e.g. changing SegmentCount) - those keep the internal "currently reached" tracking silently up to date without broadcasting, so editing values in the Details panel never spams gameplay events. If Percent later drops below a segment's threshold and climbs back past it, that segment fires again - this tracks "currently reached," not "ever reached." |

## See Also

* [Segmented Arc Gauge](../progress/segmented-arc-gauge.md)
* [Hexagonal Progress Ring](../progress/hexagonal-progress-ring.md)
