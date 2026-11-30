# Grid Panel

**A plain fixed-column grid that fills left to right, then top to bottom.**

![Grid Panel](../docs-assets/grid-panel.gif)

Stock UMG's Uniform Grid Panel makes you set a row and column on every child. Grid Panel just takes children in order and places them. Every cell is the same size, so it never fights you over sizing.

**Good for:**

* Achievement walls and icon grids
* Level select screens
* Anything that just needs clean rows and columns

## Set It Up

1. Drag **Grid Panel** from the palette.
2. Set **Columns** (how many per row) and **Cell Size**.
3. Set **Margin** for the gap between cells.
4. Drop children in. They fill row by row in Hierarchy order.

## Tips & Gotchas

* Every child gets **Position Offset** (a nudge on top of where the panel puts it), **Size Mode** (Fixed uses **Size**, Auto Size uses the child's own size) and **Z Order** in its Slot properties.
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.
* Want slanted rows? [Oblique Panel](oblique-panel.md) is a Grid Panel with a shear per row.
* Want tiles of different sizes? Use [Bento Grid Panel](bento-grid-panel.md).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Columns` | Integer | `3` | Number of columns before wrapping to the next row. Must be at least 1. |
| `Cell Size` | Vector 2D | `100, 100` | Footprint reserved per cell, in pixels, before Margin is added between cells. |
| `Margin` | Vector 2D | `8, 8` | Gap added between adjacent cells, in pixels. |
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
| `Refresh Layout()` |  | Recomputes the grid layout immediately - call after changing Columns/CellSize/Margin at runtime via Blueprint/C++. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Oblique Panel](../layout/oblique-panel.md)
* [Bento Grid Panel](../layout/bento-grid-panel.md)
* [Hexagonal Panel](../layout/hexagonal-panel.md)
