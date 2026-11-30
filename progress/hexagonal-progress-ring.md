# Hexagonal Progress Ring

**A cooldown ring in the shape of a hexagon.**

![Hexagonal Progress Ring](../docs-assets/hex-progress-ring.gif)

Radial Progress Bar, but with straight edges. Same track, fill and pip system. **Start Angle** also sets where the corners are, so `-90` gives a pointy-top hex.

**Good for:**

* Hex-framed ability icons
* UIs built around a hex theme
* Pairing with [Hexagonal Panel](../layout/hexagonal-panel.md)

## Set It Up

1. Drag **Hexagonal Progress Ring** from the palette.
2. Set **Track Brush** and **Fill Brush**.
3. Set **Inner Radius** and **Outer Radius** (center to corner).
4. Drive it with **Set Percent**.

## Tips & Gotchas

* **Segment Count** `6` gives one pip per edge.
* At runtime use **Set Percent**, not a plain Set. See [Core Concepts](../getting-started/core-concepts.md).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Track Brush` | Slate Brush |  | Brush for the always-visible background band, drawn across the full hexagon regardless of Percent. Ignored entirely if bShowTrack is false. |
| `Fill Brush` | Slate Brush |  | Brush for the Percent-driven band. |
| `Show Track` | Boolean | `true` | Whether the background Track band draws at all. |
| `Inner Radius` | Float | `100` | Distance from this widget's own center to the hexagon's inner corners, in pixels. |
| `Outer Radius` | Float | `140` | Distance from this widget's own center to the hexagon's outer corners, in pixels. Should fit within roughly half this widget's own allotted area to avoid clipping. |
| `Start Angle` | Float | `-90` | Angle hexagon corner 0 sits at, and where Percent=0 begins, in degrees (standard screen-space convention, Y-down). Defaults to -90 (straight up), a pointy-top hexagon. |
| `Sweep Angle` | Float | `360` | Total angle the FULL bar (Percent=1) covers, in degrees. 360 = the complete hexagon loop, less = a partial hex-dial arc. |
| `Clockwise` | Boolean | `true` | If true, the fill proceeds clockwise from StartAngle; if false, counter-clockwise. |
| `Percent` | Float | `0` | How much of the ring is filled, 0-1. Call SetPercent at runtime instead of a plain Blueprint "Set" - see SetPercent, which is also what fires OnSegmentReached. |
| `Segment Count` | Integer | `1` | 1 (the default) draws a single smooth continuous fill band. Greater than 1 splits the fill into that many discrete "pip" bands (e.g. 6, one per hexagon edge) separated by SegmentGapDegrees, with the currently-filling pip itself filling smoothly - both looks are the exact same underlying algorithm, not two separate code paths. Same convention as Radial Progress Bar's own SegmentCount. |
| `Segment Gap Degrees` | Float | `0` | Angular gap between adjacent segments, in degrees - same clamp-to-step/symmetric-shrink convention as Radial Progress Bar's own SegmentGapDegrees. Irrelevant when SegmentCount is 1. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Last Reached Segment Index()` | Integer | Highest segment index currently fully lit - INDEX_NONE if none (Percent hasn't reached the first segment's threshold yet). *(pure)* |
| `Set Percent(Float New Percent)` |  | Runtime setter for Percent - see SetPercent for why this exists instead of a plain Blueprint "Set". Also the only place OnSegmentReached ever fires from. |
| `Set Fill Brush(Slate Brush New Fill Brush)` |  | Runtime setter for FillBrush - useful for state-driven recoloring. |
| `Set Track Brush(Slate Brush New Track Brush)` |  | Runtime setter for TrackBrush. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Segment Reached` | `Segment Index` (Integer) | Fires once for each segment SetPercent's new value fully lights that the old value hadn't - same semantics as Radial Progress Bar's own OnSegmentReached (see that widget's own comment for the full behavior). A separate delegate type from Radial Progress Bar's, so the Blueprint pin doesn't cross-reference an unrelated widget's event. |

## See Also

* [Radial Progress Bar](../progress/radial-progress-bar.md)
* [Hexagonal Panel](../layout/hexagonal-panel.md)
