# Multi-Stat Radar Chart

**The RPG spider-web stat chart.**

![Multi-Stat Radar Chart](../docs-assets/radar-chart.gif)

One axis per stat, spaced evenly around the center, filled and outlined. Each stat can have its own color, and the colors blend across the shape.

**Good for:**

* Character stat screens
* Comparing two units (stack two charts)
* Weapon and car stats

## Set It Up

1. Drag **Multi-Stat Radar Chart** from the palette.
2. Add at least 3 **Stats** (label, value, color).
3. Set **Max Value** (default 100) and **Radius**.
4. At runtime call **Set Stat Value** or **Set Stats**.

## Tips & Gotchas

* For a comparison, stack two charts in an Overlay and give the top one a see-through fill.
* **Grid Ring Count** 0 hides the background web.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Stats` | Array of UMGGrouperRadarStat |  | The chart's axes, in spoke order. Fewer than 3 draws nothing - a sensible polygon needs at least 3 axes. |
| `Max Value` | Float | `100` | Shared normalization ceiling across every axis - a Stat's Value reaches the outer Radius when it equals this. Distinct from the 0-1 Percent convention the Progress Bar widgets use; radar stats are usually authored on a bigger scale (e.g. 0-100). |
| `Radius` | Float | `150` | Outer radius, in pixels, where Value == MaxValue lands. |
| `Start Angle` | Float | `-90` | Angle of the first axis, in degrees (standard screen-space convention, Y-down - see StartAngle). Defaults to -90 (straight up / 12 o'clock). |
| `Clockwise` | Boolean | `true` | If true, axes proceed clockwise from StartAngle; if false, counter-clockwise. |
| `Fill Brush` | Slate Brush |  | Fill for the stat polygon. Can be a Material, same as every other visual in this module. |
| `Outline Color` | Linear Color | `White` | Color of the polygon's outline stroke. |
| `Outline Thickness` | Float | `2` | Thickness of the polygon's outline stroke, in pixels. |
| `Grid Ring Count` | Integer | `4` | Concentric background rings drawn behind the polygon, evenly spaced from the center out to Radius, plus one straight spoke per axis. 0 disables the whole background grid (rings and spokes both). |
| `Grid Color` | Linear Color | `1, 1, 1, 0.15` | Color of the background grid rings/spokes. Defaults to a subtle, barely-visible white. |
| `Grid Line Thickness` | Float | `1` | Thickness of the background grid rings/spokes, in pixels. |
| `Show Labels` | Boolean | `true` | Whether each axis's Stats[i].Label is drawn at its spoke end. |
| `Label Font` | Slate Font Info |  | Font used for axis labels. |
| `Label Color` | Linear Color | `White` | Color of axis labels. |
| `Label Offset` | Float | `20` | Extra distance beyond Radius, in pixels, where axis labels are placed. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Stats(Array of UMGGrouperRadarStat New Stats)` |  | Replaces the whole Stats array and repaints - the runtime entry point for a full stat recompute. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widget, so the change would silently not appear. |
| `Set Stat Value(Integer Stat Index, Float New Value)` |  | Updates one stat's Value in place (e.g. "just Strength changed") without touching any other axis or rebuilding the array. No-ops on an out-of-range StatIndex. |

### Data Types

#### UMGGrouperRadarStat

One axis of the radar chart - a labeled value plotted along its own spoke.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Label` | Text |  | Text drawn at this axis's spoke end, outside the chart. Left empty to skip the label for this one axis, even if bShowLabels is true on the owning chart. |
| `Value` | Float | `0` | Where this axis's vertex sits, from 0 (center) to MaxValue (the chart's outer Radius) - see MaxValue. |
| `Color` | Linear Color | `White` | This axis's own color at its perimeter vertex. Adjacent axes' colors blend smoothly across the polygon between them via ordinary GPU vertex-color interpolation - ordinary triangle rasterization, not anything this widget computes itself - so no extra geometry is needed to get a gradient/blended look; it's just each vertex having its own color. Stays at White (the default) means "no per-axis tint" - multiplied together with FillBrush's own TintColor, so a chart that never sets this away from White renders identically to one authored before this property existed. |

## See Also

* [Player Card](../inventory/player-card.md)
