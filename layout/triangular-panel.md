# Triangular Panel

**Stacks children into a pyramid: 1, then 2, then 3...**

![Triangular Panel](../docs-assets/triangular-panel.gif)

Row 1 holds one child, row 2 holds two, and so on, each row centered under the one above. You set one gap and the panel does the rest.

**Good for:**

* Bowling pins and card pyramids
* Tournament seeding displays
* Squad formations

## Set It Up

1. Drag **Triangular Panel** from the palette.
2. Set **Margin** for the gap between children.
3. Untick **Apex At Top** to flip it upside down.
4. Drop children in. 1, 3, 6, 10 or 15 children give you a full triangle.

## Tips & Gotchas

* Child size comes from each child's Slot **Size**. Keep them the same for a clean pyramid.
* Changed a shape setting (Columns, Radius...) from Blueprint at runtime? Call **Refresh Layout** afterwards. In the Designer it updates on its own.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Margin` | Vector 2D | `60, 60` | Gap between adjacent children within a row (X) and between rows (Y), in pixels. |
| `Apex At Top` | Boolean | `true` | If true, row 0 (the single apex child) is at the top and rows widen going down. If false, the triangle is flipped (apex at the bottom). |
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
| `Refresh Layout()` |  | Recomputes the triangular layout immediately - call after changing Margin/bApexAtTop at runtime via Blueprint/C++. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |
