# Radar Panel

**Places each child by its own distance and bearing, with optional range rings behind them.**

![Radar Panel](../docs-assets/radar-panel.gif)

Circular Panel spreads children out evenly. Radar Panel doesn't: each child says how far out it is (**Distance**, 0 to 1) and at what angle. That's how a sonar or radar screen works. Turn on **Draw Range Rings** for the rings and spokes behind them.

**Good for:**

* "Nearby things" tactical displays
* Sonar and radar screens
* Hand-placed layouts around a center

## Set It Up

1. Drag **Radar Panel** from the palette and center it.
2. Set **Max Radius**. A child with Distance `1` sits there.
3. Drop children in. On each one, set **Distance** and **Angle** under Slot.
4. Tick **Draw Range Rings** and set **Grid Ring Count** and **Grid Spoke Count**.

## Tips & Gotchas

* **Auto Distribute Angle** spaces children evenly and only keeps their Distance. Handy for a list of nearby players.
* **Draw Rings In Front** puts the grid over the children.
* Not to be mixed up with [Minimap Radar](../hud/minimap-radar.md) (tracks real actors) or [Multi-Stat Radar Chart](../charts/radar-chart.md) (a stat web).
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Max Radius` | Float | `200` | Distance from this panel's own center that Distance=1 maps to, in pixels. |
| `Start Angle` | Float | `-90` | Angle added to every child's own Angle (standard screen-space convention, Y-down). Defaults to -90 (straight up), matching Circular Panel's own default. |
| `Clockwise` | Boolean | `true` | If true, a child's own positive Angle sweeps clockwise from StartAngle; if false, counter-clockwise. |
| `Auto Distribute Angle` | Boolean | `false` | If true, every child's own Angle is ignored and overwritten each rearrange pass with an evenly spaced value instead (360 / child count apart, same formula Circular Panel uses for its whole ring) - Distance stays fully manual either way, since that's the actual "radar" data each child represents. Useful when you want children arranged tidily around the ring without hand- authoring every one's own bearing, e.g. a dynamically populated "nearby entities" list. |
| `Draw Range Rings` | Boolean | `false` | Draws a background reference grid - concentric range rings plus a few bearing spokes - behind (or in front of, see bDrawRingsInFront) the actual children. |
| `Grid Ring Count` | Integer | `4` | How many concentric range rings to draw, evenly spaced from the center out to MaxRadius. |
| `Grid Spoke Count` | Integer | `4` | How many bearing spokes radiate from the center out to MaxRadius, evenly spaced starting at StartAngle. 0 disables spokes, leaving just the rings. |
| `Grid Color` | Linear Color | `1, 1, 1, 0.15` | Color of both the rings and the spokes. |
| `Grid Line Thickness` | Float | `1` | Line thickness of both the rings and the spokes, in pixels. |
| `Grid Circle Resolution` | Integer | `48` | How many straight segments approximate each ring's curve - rings are true circles here, independent of GridSpokeCount (unlike Radar Chart's own rings, which are N-sided polygons tied to its stat count). |
| `Draw Rings In Front` | Boolean | `false` | If true, the grid draws on top of children instead of behind them. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Distance` | Float | `0.5` | How far out from the panel's own center this child sits, 0-1 - 1 lands exactly at the owning panel's own MaxRadius. |
| `Angle` | Float | `0` | Bearing this child sits at, in degrees - added on top of the owning panel's own StartAngle (and flipped by bClockwise), the same way Circular Panel's StartAngle rotates its whole ring, so re-orienting the whole panel is a one-property change rather than re-authoring every child's own Angle. Overwritten automatically every rearrange pass when the owning Radar Panel's own bAutoDistributeAngle is true (evenly spaced instead of manually authored) - this field still shows whatever the last computed value was, so the Details panel never displays a stale/misleading number, but hand-edits won't stick while that's on. |
| `Position Offset` | Vector 2D | `ZeroVector` | Manual nudge applied on top of the panel's formula-computed position, in local panel space (pixels). *(from Grouper Slot)* |
| `Size Mode` | UMGGrouperSizeMode | `Fixed` | How this child's size is determined. See UMGGrouperSizeMode. Defaults to the owning panel's DefaultSizeMode when added. *(from Grouper Slot)* |
| `Size` | Vector 2D | `100, 100` | Used only when SizeMode is Fixed; ignored (the child's own desired size is used instead) when AutoSize. *(from Grouper Slot)* |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  *(from Grouper Slot)* |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  *(from Grouper Slot)* |
| `Z Order` | Integer | `0` | Z-order within the panel's underlying constraint canvas; higher draws on top. *(from Grouper Slot)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Refresh Layout()` |  | Recomputes every child's polar position immediately - call after changing MaxRadius/StartAngle/bClockwise at runtime via Blueprint/C++. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

## See Also

* [Minimap Radar](../hud/minimap-radar.md)
* [Circular Panel](../layout/circular-panel.md)
