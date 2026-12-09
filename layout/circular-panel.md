# Circular Panel

**Spaces children evenly around a circle or any part of one.**

![Circular Panel](../docs-assets/circular-panel.gif)

Circular Panel puts every child on a ring around its own center. It stays a true circle wherever you put it, so you don't have to tune "Size to Content" or parent alignment. It's also the base of the whole [Radial Menu](../radial/radial-menu.md) family.

**Good for:**

* Perk rings and color pickers
* Loading spinners made of icons
* A base to build your own radial layouts

## Set It Up

1. Drag **Circular Panel** from the palette and center it.
2. Set **Radius** in pixels.
3. Set **Sweep Angle**: `360` for a full ring, less for an arc.
4. Set **Start Angle** for where the first child sits (`-90` is the top).
5. Drop children in. They spread out evenly.

## Tips & Gotchas

* **Wedge Margin Degrees** adds a gap between [Radial Arc Button](../radial/radial-arc-button.md) slices. It doesn't affect other children.
* Tick **Show Wedge Debug** to see every child index, its slice and which way the count goes.
* Want clicks anywhere in a slice to count? Use [Radial Menu](../radial/radial-menu.md), which is a Circular Panel with hit testing.
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Radius` | Float | `150` | Distance from the panel's center to each child's position, in pixels. |
| `Start Angle` | Float | `0` | Angle of the first child, in degrees. 0 = directly right of center, 90 = directly below (standard screen-space convention, Y-down). |
| `Sweep Angle` | Float | `360` | Total angle covered by all children, in degrees. 360 = full circle, 180 = hemisphere/half-circle, anything else = an arbitrary arc. |
| `Clockwise` | Boolean | `true` | If true, children proceed clockwise from StartAngle; if false, counter-clockwise. |
| `Wedge Margin Degrees` | Float | `0` | Angular gap, in degrees, subtracted symmetrically from each wedge's angular allocation before it's handed to that wedge's content - visible spacing between wedges. Only Radial Arc Button actually has a rendered angular span for this to shrink (a Radial Button rotates a flat image with no "span" concept, so this has no visible effect on one); everything else about this panel's placement math is unaffected. Expressed in degrees rather than pixels deliberately: since arc length = Radius * angle, the SAME small value here (e.g. 3-5) produces a proportionally larger pixel gap as Radius grows, so the ring still tiles evenly and reads as a clean circle at any size without retuning per-radius. Clamped internally to each wedge's own AngleStep, so an oversized value can never invert a wedge's arc (start angle crossing past its end angle) rather than just shrinking it to zero width. |
| `Show Wedge Debug` | Boolean | `false` | Draws every wedge's hierarchy index (#0, #1...), its start/end edges and angle range, and a green arrow showing where #0 starts and which way the count goes. On a Radial Menu it also highlights the hovered wedge and draws the last stick direction in blue. Works in the Designer and in PIE; turn it off for shipping. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Position Offset` | Vector 2D | `ZeroVector` | Manual nudge applied on top of the panel's formula-computed position, in local panel space (pixels). |
| `Size Mode` | UMGGrouperSizeMode | `Fixed` | How this child's size is determined. See UMGGrouperSizeMode. Defaults to the owning panel's DefaultSizeMode when added. |
| `Size` | Vector 2D | `100, 100` | Used only when SizeMode is Fixed; ignored (the child's own desired size is used instead) when AutoSize. |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  |
| `Z Order` | Integer | `0` | Z-order within the panel's underlying constraint canvas; higher draws on top. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Refresh Layout()` |  | Recomputes the circular layout immediately - call after changing Radius/StartAngle/SweepAngle at runtime via Blueprint/C++. |
| `Get Wedge Angle Range(Integer Wedge Index, Float Out Start Angle, Float Out End Angle)` | Boolean | Gets the slice of the circle a wedge owns. Wedges are split evenly in hierarchy order, and each one is centered on where its child sits, so layout and hit-testing both read from here and can't drift apart.<br>`Wedge Index`: Hierarchy index of the child.<br>`Out Start Angle`: Edge the wedge starts at, in degrees (screen-space, Y-down).<br>`Out End Angle`: Edge the wedge ends at, one step further in the panel's direction (lower than start when counter-clockwise).<br>Returns: False if WedgeIndex is out of range. *(pure)* |
| `Resolve Wedge Index From Angle(Float Cursor Angle Degrees)` | Integer | Finds which wedge owns an angle by checking it against every wedge's range from GetWedgeAngleRange. Mouse, gamepad and the Multi-Ring menu all go through this one function.<br>`Cursor Angle Degrees`: Angle to test, any value (it gets wrapped), screen-space Y-down.<br>Returns: The wedge's hierarchy index, or INDEX_NONE if no wedge covers it (the open gap of a partial sweep, or no children). *(pure)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Radial Menu](../radial/radial-menu.md)
* [Orbital Stat Viewer](../layout/orbital-stat-viewer.md)
* [Radar Panel](../layout/radar-panel.md)
