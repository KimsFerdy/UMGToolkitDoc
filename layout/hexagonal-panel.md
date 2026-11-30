# Hexagonal Panel

**A honeycomb grid where hex tiles actually interlock.**

![Hexagonal Panel](../docs-assets/hexagonal-panel.gif)

Every other row (or column) is pushed over by half a cell, so hex tiles slot into each other like a strategy map. The panel only places them. The hex look comes from your own tile art.

**Good for:**

* Strategy map overlays
* Honeycomb skill grids
* Hex-themed inventories

## Set It Up

1. Drag **Hexagonal Panel** from the palette.
2. Set **Hex Radius**: the distance from a hex's center to its corner.
3. Set **Columns** and **Margin**.
4. Tick **Pointy Top** for pointy-top hexes (rows offset), untick for flat-top (columns offset).
5. Drop in hex-shaped images.

## Tips & Gotchas

* Set each child's Slot **Size** to match your hex art, or use Auto Size.
* Pairs well with [Hexagonal Progress Ring](../progress/hexagonal-progress-ring.md), which uses the same Hex Radius idea.
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Hex Radius` | Float | `60` | Center-to-corner "radius" of one hex cell, in pixels - drives the natural tessellation spacing between adjacent hexes. |
| `Pointy Top` | Boolean | `true` | If true (the default), hexes are pointy-top (a point at top/bottom, flat sides left/right) and every other ROW is offset. If false, hexes are flat-top (flat top/bottom, a point left/right) and every other COLUMN is offset. |
| `Columns` | Integer | `4` | Number of hexes per row before wrapping to the next one - same meaning as Grid Panel's own Columns. |
| `Margin` | Vector 2D | `4, 4` | Extra gap added beyond the natural tessellated spacing, in pixels - 0 tiles hexes edge-to-edge with no gap. |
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
| `Refresh Layout()` |  | Recomputes the hex grid layout immediately - call after changing HexRadius/bPointyTop/Columns/Margin at runtime via Blueprint/C++. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |
