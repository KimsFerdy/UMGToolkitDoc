# Data Chart

**A labeled chart with your own axis ticks and several line or bar series.**

![Data Chart](../docs-assets/data-chart.gif)

You choose exactly which values get a tick and label on each axis. Each series has real X and Y points, its own style and color. Overlay bars under lines, or several lines at once.

**Good for:**

* Stats and analytics screens
* Damage-over-time comparisons
* Economy and resource graphs

## Set It Up

1. Drag **Data Chart** from the palette.
2. Fill **X Axis Ticks** and **Y Axis Ticks** (at least 2 each).
3. Add **Series**, each with a Style (Line or Bar) and colors.
4. At runtime, **Add Series** gives you an index. Then call **Add Point** with it.

## Tips & Gotchas

* A tick with no label shows its value.
* **Max Points Per Series** scrolls old points off.
* Removing a series shifts the later indexes down.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Series` | Array of UMGGrouperDataChartSeries |  | The plotted datasets, drawn in list order (later entries draw on top of earlier ones). |
| `X Axis Ticks` | Array of UMGGrouperDataChartAxisTick |  | Authored calibration marks for the horizontal axis, in data-space. Needs at least 2 to define a valid range - fewer draws nothing (same degenerate-safe convention as every other widget in this module). Sorted by Value internally before use, so authoring order in the array doesn't matter. |
| `Y Axis Ticks` | Array of UMGGrouperDataChartAxisTick |  | Authored calibration marks for the vertical axis, in data-space. Same rules as XAxisTicks. |
| `Padding` | Float | `4` | Uniform inset, in pixels, between the widget's own edges and the drawn chart area. |
| `Show Axis Labels` | Boolean | `true` | Whether XAxisTicks/YAxisTicks labels are drawn along the chart's bottom/left edges. |
| `Axis Label Margin` | Float | `28` | Space reserved along the bottom (for X labels) and left (for Y labels) edges for axis label text, in pixels - on top of Padding. Ignored when bShowAxisLabels is false. |
| `Axis Label Font` | Slate Font Info |  |  |
| `Axis Label Color` | Linear Color | `White` |  |
| `Draw Grid` | Boolean | `false` | Draws a static background reference grid behind every series, so values can be read off the chart without guessing blindly - a plain backdrop, not something that reacts to Series data. |
| `Grid Style` | UMGGrouperChartGridStyle | `Lines` | Lines = plain colored reference lines; TiledImage = a custom brush repeated GridColumns x GridRows times instead. |
| `Grid Columns` | Integer | `4` | How many even columns/rows the grid divides the chart area into - independent of how many XAxisTicks/YAxisTicks you've authored, since those aren't necessarily evenly spaced. |
| `Grid Rows` | Integer | `4` |  |
| `Vertical Grid Color` | Linear Color | `1, 1, 1, 0.15` | Vertical reference line color, Lines style only. |
| `Horizontal Grid Color` | Linear Color | `1, 1, 1, 0.15` | Horizontal reference line color, Lines style only. |
| `Grid Line Thickness` | Float | `1` | Reference line thickness, in pixels, Lines style only. |
| `Grid Cell Brush` | Slate Brush |  | The "one grid square" brush, tiled GridColumns x GridRows times across the chart area, TiledImage style only. Can be a Material, same as every other brush in this module. |
| `Max Points Per Series` | Integer | `200` | How many points AddPoint keeps around per series before scrolling the oldest one off - the live-ticker history window, same meaning as Sparkline's MaxDataPoints. Editing Series/a series' own Points directly (or via SetSeries/SetSeriesPoints) ignores this. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Series(Array of UMGGrouperDataChartSeries New Series)` |  | Replaces the whole Series array and repaints. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widget, so the change would silently not appear. |
| `Set X Axis Ticks(Array of UMGGrouperDataChartAxisTick New Ticks)` |  | Replaces the whole XAxisTicks array and repaints. See SetSeries for why this exists. |
| `Set Y Axis Ticks(Array of UMGGrouperDataChartAxisTick New Ticks)` |  | Replaces the whole YAxisTicks array and repaints. See SetSeries for why this exists. |
| `Add Series(UMGGrouperDataChartSeries New Series)` | Integer | Appends NewSeries to Series and repaints - returns its index, since Series is a plain array and nothing else assigns it a stable identity. Hang onto the returned index for later per-series calls (AddPoint, RemoveSeries, etc). |
| `Remove Series(Integer Series Index)` |  | Removes the series at SeriesIndex and repaints. No-ops on an out-of-range index. Shifts every later series' index down by one - don't reuse a cached index across a RemoveSeries call without re-checking it. |
| `Get Series Count()` | Integer | How many entries Series currently has. *(pure)* |
| `Add Point(Integer Series Index, Vector 2D New Point)` |  | Appends one new point to the series at SeriesIndex and scrolls its oldest point off once there are more than MaxPointsPerSeries - the per-series live-ticker entry point, same role as Sparkline's AddValue. No-ops on an out-of-range SeriesIndex. |
| `Update Latest Point(Integer Series Index, Vector 2D New Point)` |  | Overwrites the most recently added point of the series at SeriesIndex in place instead of appending - for a still-forming data point that gets refined by repeated ticks before the next AddPoint finalizes it, same role as Sparkline's UpdateLatestCandle. If that series has no points yet, behaves like AddPoint(SeriesIndex, NewPoint) instead of silently doing nothing. No-ops on an out-of-range SeriesIndex. |
| `Set Series Points(Integer Series Index, Array of Vector 2D New Points)` |  | Replaces the Points array of just the series at SeriesIndex and repaints - lighter than resending the whole Series array through SetSeries when only one dataset changed. No-ops on an out-of-range SeriesIndex. |
| `Clear Series Points(Integer Series Index)` |  | Empties the Points of the series at SeriesIndex (keeps its Style/colors/etc) and repaints. No-ops on an out-of-range SeriesIndex. |
| `Get Point Count(Integer Series Index)` | Integer | How many points the series at SeriesIndex currently has. Returns 0 on an out-of-range SeriesIndex. *(pure)* |
| `Remove Point At(Integer Series Index, Integer Index)` | Boolean | Removes the point at Index from the series at SeriesIndex and repaints. Index 0 is the oldest point. Returns false (and removes nothing) on an out-of-range SeriesIndex or Index. |
| `Remove Last Point(Integer Series Index, Integer Only If Count Above = 0)` | Boolean | Removes the NEWEST point from the series at SeriesIndex, but only while that series' Points currently holds MORE than OnlyIfCountAbove entries - so repeated calls can never drain the series below that floor. E.g. pass 10 to peel recent points off while always keeping at least ten. Leave it at 0 to always remove (down to empty). Returns false when the guard (or an already-empty series, or an out-of-range SeriesIndex) blocked the removal. To drop the OLDEST point instead, call RemovePointAt(SeriesIndex, 0) - and note AddPoint already does that automatically past MaxPointsPerSeries. |

### Data Types

#### UMGGrouperDataChartSeries

One plotted dataset within a Data Chart - unlike Sparkline's index-based Values, Points carry explicit X/Y data-space coordinates, since DataChart's axes have real, independently-calibrated ranges.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Points` | Array of Vector 2D |  | X/Y pairs in data-space (the same space XAxisTicks/YAxisTicks are authored in), drawn/connected in list order. |
| `Style` | UMGGrouperDataChartSeriesStyle | `Line` |  |
| `Line Color` | Linear Color | `White` | Polyline color, Line style only. |
| `Line Thickness` | Float | `2` | Polyline thickness in pixels, Line style only. |
| `Bar Brush` | Slate Brush |  | Brush each bar is filled with, Bar style only. Can be a Material, same as every other brush in this module. |
| `Bar Width` | Float | `12` | Bar width in pixels, Bar style only - a fixed pixel width rather than Sparkline's slot-ratio convention, since Points aren't necessarily evenly spaced here. |

#### UMGGrouperDataChartAxisTick

One labeled calibration mark on a Data Chart axis - see XAxisTicks/YAxisTicks.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Value` | Float | `0` | Where this tick sits, in data-space (the same space Series::Points are authored in). |
| `Label` | Text |  | Text drawn at this tick. Left empty to auto-format Value instead. |

#### UMGGrouperChartGridStyle

How a chart's static background reference grid is rendered. Shared between Sparkline and Data Chart.

| Value | What it means |
| --- | --- |
| `Lines` | Plain colored vertical/horizontal reference lines. |
| `TiledImage` | A single dev-supplied brush, tiled Columns x Rows times across the chart area - a repeating graph-paper/texture look instead of plain lines. |

#### UMGGrouperDataChartSeriesStyle

Which visual a single UMGGrouperDataChartSeries draws as.

| Value | What it means |
| --- | --- |
| `Line` | A polyline connecting this series' own Points, in list order. |
| `Bar` | A vertical bar at each of this series' own Points. |

## See Also

* [Sparkline](../charts/sparkline.md)
