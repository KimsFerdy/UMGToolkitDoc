# Crosshair Modifiers

**A crosshair that spreads, shows hit markers and fills a charge ring.**

![Crosshair Modifiers](../docs-assets/crosshair.gif)

Four lines, an optional center dot, a hit marker and a charge ring, all in one widget. **Set Spread Pixels** widens it, **Trigger Hit Marker** flashes the X, **Set Charge Percent** fills the ring.

**Good for:**

* Shooter crosshairs
* Bow and charged-shot aiming
* Hit confirmation

## Set It Up

1. Drag **Crosshair Modifiers** from the palette and center it.
2. Set **Line Length**, **Line Thickness**, **Base Gap** and color.
3. Each frame, call **Set Spread Pixels** from your weapon's spread.
4. On hit, call **Trigger Hit Marker** (pass true for a crit).

## Tips & Gotchas

* It snaps to new values. Interpolate the spread yourself for a smooth look.
* Turn off single lines (say Show Top Line) for a T-shaped reticle.
* The hit marker hides itself after **Hit Marker Display Duration**.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Show Top Line` | Boolean | `true` |  |
| `Show Bottom Line` | Boolean | `true` |  |
| `Show Left Line` | Boolean | `true` |  |
| `Show Right Line` | Boolean | `true` |  |
| `Line Length` | Float | `12` | Length of each shown line, in pixels. |
| `Line Thickness` | Float | `2` |  |
| `Base Gap` | Float | `4` | Gap between the center and where a line starts, at rest (SpreadPixels = 0), in pixels. |
| `Crosshair Color` | Linear Color | `White` |  |
| `Spread Pixels` | Float | `0` | Added on top of BaseGap - the "dynamic spread" itself. Call SetSpreadPixels at runtime (e.g. widening while moving/firing, narrowing while aiming/standing still) instead of editing this directly - see that function for why. |
| `Show Center Dot` | Boolean | `false` |  |
| `Center Dot Size` | Float | `3` |  |
| `Center Dot Color` | Linear Color | `White` |  |
| `Hit Marker Size` | Float | `10` |  |
| `Hit Marker Thickness` | Float | `2` |  |
| `Hit Marker Color` | Linear Color | `1, 0.2, 0.1` |  |
| `Critical Hit Marker Color` | Linear Color | `1, 0.85, 0.1` | Color used instead of HitMarkerColor when TriggerHitMarker's bIsCritical is true - e.g. a headshot/crit reading distinctly from a normal hit. |
| `Critical Hit Marker Size Multiplier` | Float | `1.4` | HitMarkerSize is multiplied by this when TriggerHitMarker's bIsCritical is true. |
| `Hit Marker Display Duration` | Float | `0.2` | How long the hit marker stays visible after TriggerHitMarker before auto-hiding, in seconds. 0 disables auto-hide entirely - it then stays until ClearHitMarker() is called manually. |
| `Show Charge Ring` | Boolean | `false` | Draws a partial ring around the crosshair showing ChargePercent - a charged-shot buildup indicator. |
| `Show Charge Track` | Boolean | `true` | Whether the always-full-360 background band draws behind the ChargePercent-driven fill - same Track/Fill convention as Radial Progress Bar. |
| `Charge Track Brush` | Slate Brush |  |  |
| `Charge Fill Brush` | Slate Brush |  | Can be a Material, same as every other progress fill in this module - any glow/pulse on the charge ring is the material's job, not an engineered widget feature. |
| `Charge Ring Radius` | Float | `20` | Outer radius of the ring, in pixels. |
| `Charge Ring Thickness` | Float | `3` | Band width - inner radius is ChargeRingRadius minus this. |
| `Charge Ring Start Angle` | Float | `-90` | Angle ChargePercent=0 starts from, in degrees (standard screen-space convention, Y-down). Defaults to -90 (12 o'clock), same as Radial Progress Bar's own default. |
| `Charge Ring Clockwise` | Boolean | `true` |  |
| `Arc Resolution` | Integer | `24` | How many straight-line segments approximate the ring's curve - same meaning as Radial Progress Bar's own ArcResolution, shared by both the Track and Fill bands here. |
| `Charge Percent` | Float | `0` | How full the charge ring is, 0-1. Call SetChargePercent at runtime instead of editing this directly - see that function for why. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Spread Pixels(Float New Spread Pixels)` |  | Runtime setter for SpreadPixels - the one you'll actually call every tick for a live "spread widens while moving/firing" crosshair. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widget, so the change would silently not appear. |
| `Set Charge Percent(Float New Charge Percent)` |  | Runtime setter for ChargePercent - see SetSpreadPixels for why this exists. |
| `Trigger Hit Marker(Boolean Is Critical = false)` |  | Shows the hit marker (or restarts its auto-hide countdown if already showing) - call this every time a hit registers. Fires OnHitMarkerTriggered. |
| `Clear Hit Marker()` |  | Hides the hit marker immediately, bypassing HitMarkerDisplayDuration - call this if you're driving its visibility fully manually (HitMarkerDisplayDuration = 0). |
| `Is Hit Marker Visible()` | Boolean |  *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Hit Marker Triggered` | `Is Critical` (Boolean) | Fires every time TriggerHitMarker is called, with whichever bIsCritical value was passed - the cue for an attached sound/flash. |

## See Also

* [Radial Progress Bar](../progress/radial-progress-bar.md)
