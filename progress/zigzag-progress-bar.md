# Zigzag Progress Bar

**A bar that follows a zigzag path, with a hook to make it tremble.**

![Zigzag Progress Bar](../docs-assets/zigzag-progress-bar.gif)

The bar follows a path of points that go up and down. **Set Point Offset** moves one point, so you can shake the bar when something takes damage. **Reset Point Offsets To Default** puts it back.

**Good for:**

* Heart monitor and lie-detector bars
* "System failing" glitch bars
* Hit reactions on a health bar

## Set It Up

1. Drag **Zigzag Progress Bar** from the palette.
2. Pick **Draw Style**: Line (a thin stroke) or Geometry (a filled ribbon that can use a material).
3. Set **Point Count** and **Zigzag Amplitude**.
4. Drive it with **Set Percent**.

## Making It Tremble

On a hit, run a short Timeline and call **Set Point Offset** on a few points with random values each tick. When it ends, call **Reset Point Offsets To Default**. The bar only gives you the control, the timing is yours.

## Tips & Gotchas

* Changing Point Count or Zigzag Amplitude resets the points. Start the tremble again after.
* In Line style only the brushes' tint color is used.
* At runtime use **Set Percent**, not a plain Set. See [Core Concepts](../getting-started/core-concepts.md).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | UMGGrouperZigzagOrientation | `Horizontal` | Which axis the fill grows along. |
| `Draw Style` | UMGGrouperZigzagDrawStyle | `Geometry` | How the path is drawn - a thin stroked Line, or a filled, tapering Geometry ribbon. |
| `Bar Length` | Float | `300` | The bar's extent along its own fill axis, in pixels. |
| `Point Count` | Integer | `9` | How many points are scattered along the bar's own centerline - more points make a tighter, more frequent zigzag. Changing this resets PointOffsets to the default alternating pattern (see PointOffsets). |
| `Zigzag Amplitude` | Float | `12` | The alternating offset magnitude PointOffsets is (re)generated with whenever PointCount changes, ZigzagAmplitude itself changes, or ResetPointOffsetsToDefault is called. Changing this regenerates the whole PointOffsets array to match, so a runtime "tremble" driven via SetPointOffset gets reset the next time ZigzagAmplitude (or PointCount) changes - trigger the tremble again afterward if you need it to persist through that. |
| `Point Offsets` | Array of Float |  | The real, authoritative per-point cross-axis offset - one entry per point, index-parallel to the points themselves. Auto-resized to PointCount and refilled with the default alternating +/-ZigzagAmplitude pattern whenever PointCount or ZigzagAmplitude changes; otherwise left exactly as you set it, whether authored by hand in the Designer or driven at runtime via SetPointOffset. |
| `Starting Thickness` | Float | `8` | Ribbon thickness at point 0, in pixels. Geometry style only. |
| `Ending Thickness` | Float | `16` | Ribbon thickness at the last point, in pixels. Thickness in between is interpolated via ThicknessFalloffExponent. Geometry style only. |
| `Thickness Falloff Exponent` | Float | `1` | How the ribbon's thickness propagates from StartingThickness to EndingThickness along the path - 1 is linear, greater than 1 stays thin longer then thickens quickly near the end, less than 1 thickens quickly then stays thick. Geometry style only. |
| `Line Thickness` | Float | `2` | Stroke width, in pixels. Line style only. |
| `Percent` | Float | `0` | How much of the path is filled, 0-1. Call SetPercent at runtime instead of a plain Blueprint "Set" - see SetPercent. |
| `Track Brush` | Slate Brush |  | The whole path's own always-visible backdrop. |
| `Fill Brush` | Slate Brush |  | The Percent-driven portion of the path, drawn on top of Track. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Percent(Float New Percent)` |  | Runtime setter for Percent - see SetPercent for why this exists instead of a plain Blueprint "Set". |
| `Set Point Offset(Integer Point Index, Float Offset)` |  | Overwrites the cross-axis offset of the point at PointIndex and repaints - the runtime "tremble" hook (call repeatedly, e.g. from a Timeline, to animate a hit-reaction shake). No-ops on an out-of-range PointIndex. |
| `Get Point Count()` | Integer | How many points PointOffsets currently has (always equal to PointCount). *(pure)* |
| `Reset Point Offsets To Default()` |  | Regenerates the whole PointOffsets array back to the default alternating +/-ZigzagAmplitude pattern, using the current PointCount/ZigzagAmplitude - call this once a tremble effect (driven via SetPointOffset) should end. |

### Data Types

#### UMGGrouperZigzagOrientation

Which axis a Zigzag Progress Bar's fill grows along.

| Value | What it means |
| --- | --- |
| `Horizontal` | Fills left to right. |
| `Vertical` | Fills bottom to top. |

#### UMGGrouperZigzagDrawStyle

How a Zigzag Progress Bar's path is drawn.

| Value | What it means |
| --- | --- |
| `Line` | A stroked polyline through every point - thin, simple, uses TrackBrush/FillBrush's own TintColor as a plain line color (their actual image/Material is ignored, since a stroke can't be textured). |
| `Geometry` | A filled ribbon band following the path, tapering in thickness per-point - TrackBrush/FillBrush can be a Material, same as everywhere else in this module. |
