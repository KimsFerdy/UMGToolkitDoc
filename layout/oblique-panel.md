# Oblique Panel

**A grid where every row slides sideways, for a slanted, italic look.**

![Oblique Panel](../docs-assets/oblique-panel.gif)

Racing and fighting game menus love a slanted grid. Normally you'd hand-place every tile. Oblique Panel is a Grid Panel that pushes each row over by a fixed amount, so the whole grid leans.

**Good for:**

* Vehicle or character select screens
* Magazine-style photo walls
* Any menu that should feel fast

## Set It Up

1. Drag **Oblique Panel** from the palette.
2. Set **Columns**, **Cell Size** and **Margin** like a Grid Panel.
3. Set **Shear Offset Per Row**. Positive leans one way, negative the other.

## Tips & Gotchas

* It only moves tiles, it doesn't skew them. For skewed tiles, give each child a Render Transform shear that matches.
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Shear Offset Per Row` | Float | `20` | Horizontal offset added per row index, in pixels. Positive shears rows rightward as they go down. |
| `Columns` | Integer | `3` | Number of columns before wrapping to the next row. Must be at least 1. *(from Grid Panel)* |
| `Cell Size` | Vector 2D | `100, 100` | Footprint reserved per cell, in pixels, before Margin is added between cells. *(from Grid Panel)* |
| `Margin` | Vector 2D | `8, 8` | Gap added between adjacent cells, in pixels. *(from Grid Panel)* |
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
| `Refresh Layout()` |  | Recomputes the grid layout immediately - call after changing Columns/CellSize/Margin at runtime via Blueprint/C++. *(from Grid Panel)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Grid Panel](../layout/grid-panel.md)
