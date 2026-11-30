# Striped Progress Bar

**A bar made of slanted stripes that can taper from thin to thick.**

![Striped Progress Bar](../docs-assets/striped-progress-bar.gif)

Each segment is a slanted parallelogram, and the whole bar can get thicker from one end to the other. It's the angled boost-meter look from racing games, made from your own brushes.

**Good for:**

* Nitro and boost meters
* Stylized XP bars
* Charge-up bars

## Set It Up

1. Drag **Striped Progress Bar** from the palette.
2. Set **Bar Length**, **Starting Thickness** and **Ending Thickness**.
3. Set **Segment Count**, **Segment Gap Pixels** and **Skew Angle**.
4. Drive it with **Set Percent**.

## Tips & Gotchas

* Same thickness at both ends gives a straight bar.
* **Show Threshold Markers** draws a thin line between stripes.
* At runtime use **Set Percent**, not a plain Set. See [Core Concepts](../getting-started/core-concepts.md).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | UMGGrouperStripedBarOrientation | `Horizontal` | Which axis the fill grows along. |
| `Bar Length` | Float | `300` | The bar's extent along its own fill axis, in pixels. |
| `Starting Thickness` | Float | `16` | Cross-axis thickness at the Percent=0 end, in pixels. Equal to EndingThickness for a uniform (non-tapered) bar. |
| `Ending Thickness` | Float | `32` | Cross-axis thickness at the Percent=1 end, in pixels. Thickness in between is linearly interpolated. |
| `Skew Angle` | Float | `15` | How many degrees each segment's cross-axis edges lean - 0 draws plain axis-aligned segments. The shear amount in pixels is derived from the bar's own average thickness, so the same angle reads consistently whether the bar is thin or thick. |
| `Segment Count` | Integer | `5` | How many discrete stripes the bar is split into along its length. 1 draws one smooth continuous wedge. |
| `Segment Gap Pixels` | Float | `6` | Gap between adjacent stripes, in pixels. Irrelevant when SegmentCount is 1. |
| `Percent` | Float | `0` | How much of the bar is filled, 0-1. Call SetPercent at runtime instead of a plain Blueprint "Set" - see SetPercent, which is also what fires OnSegmentReached. |
| `Track Brush` | Slate Brush |  | Background band brush, drawn across every stripe regardless of Percent. |
| `Fill Brush` | Slate Brush |  | Percent-driven fill brush. |
| `Show Threshold Markers` | Boolean | `false` | Whether a thin marker line is drawn at each internal stripe boundary (not at the bar's own two outer edges). Off by default - this bar is meant to read as a clean set of stripes; turn it on if you specifically want threshold ticks between them. Irrelevant when SegmentCount is 1. |
| `Threshold Marker Color` | Linear Color | `1, 1, 1, 0` | Color of each threshold marker line. Defaults to fully transparent (alpha 0) as a second safety net on top of bShowThresholdMarkers defaulting off, so an accidental Designer tweak doesn't suddenly draw visible marker lines. |
| `Threshold Marker Thickness` | Float | `1` | Thickness of each threshold marker line, in pixels. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Last Reached Segment Index()` | Integer | Highest segment index currently fully lit - INDEX_NONE if none. *(pure)* |
| `Set Percent(Float New Percent)` |  | Runtime setter for Percent - see SetPercent for why this exists instead of a plain Blueprint "Set". Also the only place OnSegmentReached ever fires from. |
| `Set Fill Brush(Slate Brush New Fill Brush)` |  | Runtime setter for FillBrush. |
| `Set Track Brush(Slate Brush New Track Brush)` |  | Runtime setter for TrackBrush. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Segment Reached` | `Segment Index` (Integer) | Fires once for each segment SetPercent's new value fully lights that the old value hadn't - same semantics as Radial Progress Bar's own OnSegmentReached (see that widget's own comment for the full behavior). |

### Data Types

#### UMGGrouperStripedBarOrientation

Which axis a Striped Progress Bar's fill grows along.

| Value | What it means |
| --- | --- |
| `Horizontal` | Fills left to right - StartingThickness is the left edge's thickness, EndingThickness the right edge's. |
| `Vertical` | Fills bottom to top - StartingThickness is the bottom edge's thickness, EndingThickness the top edge's. |
