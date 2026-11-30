# Bento Grid Panel

**Tiles of different sizes that pack themselves with no gaps.**

![Bento Grid Panel](../docs-assets/bento-grid.gif)

The "bento box" look from dashboards and store pages: one big tile, some wide ones, some small ones, all fitting together. Each child says how many columns and rows it spans, and the panel finds a spot for it. A small tile later in the list fills a gap a big one left behind.

**Good for:**

* Home screens and dashboards
* Featured items in a store
* News and patch-note walls

## Set It Up

1. Drag **Bento Grid Panel** from the palette.
2. Set **Columns**, **Cell Size** (one 1x1 cell) and **Margin**.
3. Drop children in. On each one, set **Column Span** and **Row Span** under Slot.
4. The panel sizes and places every tile for you.

## Tips & Gotchas

* Tile size comes from the spans, so the Slot **Size** you type is overwritten.
* A span wider than Columns gets clamped down.
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Columns` | Integer | `4` | Number of columns in the grid. A tile's own ColumnSpan is clamped to this, so an over-wide tile still finds a spot rather than never fitting. |
| `Cell Size` | Vector 2D | `100, 100` | Footprint of ONE grid cell, in pixels, before Margin is added between cells - same meaning as Grid Panel's own CellSize. |
| `Margin` | Vector 2D | `8, 8` | Gap added between adjacent cells, in pixels - same meaning as Grid Panel's own Margin. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Column Span` | Integer | `1` | How many grid columns this tile spans, clamped to the owning panel's own Columns count. |
| `Row Span` | Integer | `1` | How many grid rows this tile spans. |
| `Position Offset` | Vector 2D | `ZeroVector` | Manual nudge applied on top of the panel's formula-computed position, in local panel space (pixels). *(from Grouper Slot)* |
| `Size Mode` | UMGGrouperSizeMode | `Fixed` | How this child's size is determined. See UMGGrouperSizeMode. Defaults to the owning panel's DefaultSizeMode when added. *(from Grouper Slot)* |
| `Size` | Vector 2D | `100, 100` | Used only when SizeMode is Fixed; ignored (the child's own desired size is used instead) when AutoSize. *(from Grouper Slot)* |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  *(from Grouper Slot)* |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  *(from Grouper Slot)* |
| `Z Order` | Integer | `0` | Z-order within the panel's underlying constraint canvas; higher draws on top. *(from Grouper Slot)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Bento Grid Slot(Integer Child Index)` | UMGGrouperBentoGridSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. |
| `Refresh Layout()` |  | Recomputes the whole packed layout immediately - call after changing Columns/CellSize/Margin, or any tile's own ColumnSpan/RowSpan, at runtime via Blueprint/C++. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

## See Also

* [Grid Panel](../layout/grid-panel.md)
