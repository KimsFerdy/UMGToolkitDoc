# Sparkline

**A tiny history graph: line, bar or candlestick, with a scrolling ticker.**

![Sparkline](../docs-assets/sparkline.gif)

Call **Add Value** and the line scrolls along, dropping the oldest point after **Max Data Points**. Switch **Style** between Line, Bar and Candlestick without touching anything else.

**Good for:**

* Heartbeat and EKG monitors
* FPS and ping graphs
* Price tickers next to an item

## Set It Up

1. Drag **Sparkline** from the palette.
2. Pick a **Style**.
3. Call **Add Value** on a timer or tick (Line and Bar), or **Add Candle** / **Update Latest Candle** (Candlestick).

## Heartbeat Monitor

Set **Baseline Value**, untick **Auto Scale**, set Min and Max around the baseline, and call **Reset To Baseline** once. Now each **Add Value** carves a spike into a flat resting line, like a hospital monitor.

## Tips & Gotchas

* **Draw Grid** adds reference lines or a tiled cell image behind the data.
* Want labeled axes? Use [Data Chart](data-chart.md). Want zoom and pan? Use [Trading Chart](trading-chart.md).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Style` | UMGGrouperSparklineStyle | `Line` | Which visual the current data is drawn as. Switching this never requires touching any other property - Values/Candles/scaling/padding all keep meaning the same thing regardless of Style. |
| `Values` | Array of Float |  | Data points for the Line/Bar styles, oldest first. Ignored when Style is Candlestick. |
| `Candles` | Array of UMGGrouperCandlestickPoint |  | OHLC candles for the Candlestick style, oldest first. Ignored when Style is Line or Bar. |
| `Auto Scale` | Boolean | `true` | If true (the default), the visible value range is computed fresh from the current data every paint (min/max of Values, or min of every Low / max of every High for Candles) - the classic sparkline behavior, since a sparkline's whole point is showing relative trend within whatever window of data is currently visible. Set false for a fixed scale instead (e.g. an EKG-style display where the voltage scale should stay constant across updates so readings are comparable over time) - MinValue/MaxValue are then used as-is instead of being computed. |
| `Min Value` | Float | `0` | Value that maps to the very bottom of the widget when bAutoScale is false. Ignored when bAutoScale is true. |
| `Max Value` | Float | `100` | Value that maps to the very top of the widget when bAutoScale is false. Ignored when bAutoScale is true. |
| `Padding` | Float | `4` | Uniform inset, in pixels, between the widget's own edges and the drawn chart - so a Line style's points don't sit flush against the border, and Bar/Candlestick don't clip. |
| `Max Data Points` | Integer | `60` | How many points AddValue/AddCandle/AddFlatCandle keep around before scrolling the oldest one off - a live ticker's whole "history window." Editing Values/Candles directly (or via SetValues/ SetCandles) ignores this - it's a cap for the scrolling entry points only, not a hard limit on the arrays themselves. |
| `Baseline Value` | Float | `0` | The Line style's resting/center value - see ResetToBaseline. Not used by Bar or Candlestick, which have their own separate "zero" conventions (the chart's own bottom edge, and each candle's own Open/Close). |
| `Draw Grid` | Boolean | `false` | Draws a static background reference grid behind the data, so values can be read off the chart without guessing blindly - a plain backdrop, not something that reacts to Values/Candles. |
| `Grid Style` | UMGGrouperChartGridStyle | `Lines` | Lines = plain colored reference lines; TiledImage = a custom brush repeated GridColumns x GridRows times instead. |
| `Grid Columns` | Integer | `4` | How many even columns/rows the grid divides the chart area into - drives both the Lines style's line count and the TiledImage style's repeat count. |
| `Grid Rows` | Integer | `4` |  |
| `Vertical Grid Color` | Linear Color | `1, 1, 1, 0.15` | Vertical reference line color, Lines style only. |
| `Horizontal Grid Color` | Linear Color | `1, 1, 1, 0.15` | Horizontal reference line color, Lines style only. |
| `Grid Line Thickness` | Float | `1` | Reference line thickness, in pixels, Lines style only. |
| `Grid Cell Brush` | Slate Brush |  | The "one grid square" brush, tiled GridColumns x GridRows times across the chart area, TiledImage style only. Can be a Material, same as every other brush in this module. |
| `Line Color` | Linear Color | `White` | Color of the Line style's polyline. |
| `Line Thickness` | Float | `2` | Thickness of the Line style's polyline, in pixels. |
| `Bar Brush` | Slate Brush |  | Brush each Bar style bar is filled with. Can be a Material, same as every other visual in this module. |
| `Bar Width Ratio` | Float | `0.7` | How much of each value's own horizontal "slot" width the bar actually fills (the rest is the gap between bars), 0-1. |
| `Up Candle Brush` | Slate Brush |  | Brush a candle's body/wick use when Close >= Open (price went up). Can be a Material. |
| `Down Candle Brush` | Slate Brush |  | Brush a candle's body/wick use when Close < Open (price went down). Can be a Material. |
| `Candle Width Ratio` | Float | `0.6` | How much of each candle's own horizontal "slot" width the body actually fills, 0-1. |
| `Wick Thickness` | Float | `1` | Thickness of each candle's wick line, in pixels. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Values(Array of Float New Values)` |  | Replaces the whole Values array and repaints - the Line/Bar runtime entry point. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widget, so the change would silently not appear. |
| `Set Candles(Array of UMGGrouperCandlestickPoint New Candles)` |  | Replaces the whole Candles array and repaints - the Candlestick runtime entry point. See SetValues for why this exists. |
| `Add Value(Float New Value)` |  | Appends one new point to Values and scrolls the oldest one off once there are more than MaxDataPoints - the Line/Bar "live ticker" entry point (as opposed to SetValues, which replaces the whole history in one go). This is the one to wire up to a Tick/timer/gameplay event for a scrolling trend chart. |
| `Add Candle(Float Open, Float High, Float Low, Float Close)` |  | Appends one complete OHLC candle and scrolls the oldest one off once there are more than MaxDataPoints - the Candlestick equivalent of AddValue, for when the candle's whole shape is already known up front (loading a saved history, a market sim that produces finished candles). High/Low are expanded to contain Open/Close if the passed values don't already - a candle whose body sticks out past its own wick isn't geometrically valid, so slightly-off data is repaired rather than rejected. The up/down coloring (UpCandleBrush vs DownCandleBrush) comes straight from Close vs Open, same as every candle however it was created. |
| `Add Flat Candle(Float Price)` |  | Appends one new candle - Open/High/Low/Close all set to Price, a valid "flat" starting candle from a single number - and scrolls the oldest one off once there are more than MaxDataPoints. Call this when a new time bucket opens at a known price (e.g. a new trading period); call UpdateLatestCandle for every tick within that same bucket instead of adding a new candle per tick - or AddCandle when you already know the whole candle up front. |
| `Update Latest Candle(Float New Price)` |  | Updates the most recently added candle in place: sets its Close to NewPrice and expands High/Low to include it if needed - simulates a live tick arriving within the current candle's time bucket without starting a new candle. If Candles is empty, this behaves like AddFlatCandle(NewPrice) instead of silently doing nothing. |
| `Start New Candle()` |  | Closes out the current candle and opens the next one AT its Close price - Open/High/Low/Close all start at the previous candle's Close, the standard trading-chart continuation (no price gap between consecutive candles). The no-argument partner to AddFlatCandle(Price): call this on your bucket timer once a feed is running, so the caller doesn't have to read the last Close back out just to pass it in again. Scrolls the oldest candle off once there are more than MaxDataPoints. Does nothing if Candles is empty - there's no previous Close to continue from, so open the very first candle with AddFlatCandle(Price) instead. |
| `Remove Value At(Integer Index)` | Boolean | Removes the value at Index from Values and repaints. Index 0 is the oldest value. Returns false (and removes nothing) on an out-of-range index. |
| `Remove Candle At(Integer Index)` | Boolean | Removes the candle at Index from Candles and repaints. Index 0 is the oldest candle. Returns false (and removes nothing) on an out-of-range index. |
| `Remove Last Value(Integer Only If Count Above = 0)` | Boolean | Removes the NEWEST value from Values, but only while Values currently holds MORE than OnlyIfCountAbove entries - so repeated calls can never drain the history below that floor. E.g. pass 10 to peel recent points off while always keeping at least ten. Leave it at 0 to always remove (down to empty). Returns false when the guard (or an already-empty array) blocked the removal. To drop the OLDEST value instead, call RemoveValueAt(0) - and note AddValue already does that automatically past MaxDataPoints. |
| `Reset To Baseline()` |  | Fills Values with MaxDataPoints copies of BaselineValue, so the Line style starts as a flat resting line - call this once up front, then drive AddValue to carve real data into it as it scrolls, the classic heart-monitor sweep. Only Line uses BaselineValue - this doesn't touch Candles. |

### Data Types

#### UMGGrouperSparklineStyle

Which visual a Sparkline draws its current data as.

| Value | What it means |
| --- | --- |
| `Line` | A smooth polyline connecting each value in Values - the classic sparkline / "heartbeat monitor" look. |
| `Bar` | A vertical bar per value in Values - a compact bar-chart look. |
| `Candlestick` | OHLC candlesticks from Candles - a thin wick (High-Low) plus a body (Open-Close), colored differently for up vs down - the trading-chart look. |

#### UMGGrouperCandlestickPoint

One OHLC (Open/High/Low/Close) candle - see Candles.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Open` | Float | `0` |  |
| `High` | Float | `0` |  |
| `Low` | Float | `0` |  |
| `Close` | Float | `0` |  |

#### UMGGrouperChartGridStyle

How a chart's static background reference grid is rendered. Shared between Sparkline and Data Chart.

| Value | What it means |
| --- | --- |
| `Lines` | Plain colored vertical/horizontal reference lines. |
| `TiledImage` | A single dev-supplied brush, tiled Columns x Rows times across the chart area - a repeating graph-paper/texture look instead of plain lines. |

## See Also

* [Data Chart](../charts/data-chart.md)
* [Trading Chart](../charts/trading-chart.md)
