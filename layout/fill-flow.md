# Fill Flow

**A single row or column where each child gets a share of the space by weight.**

![Fill Flow](../docs-assets/fill-flow.gif)

Fill Flow never wraps. It splits its width (or height) between children by **Fill Weight**, like Fill in a Horizontal Box, and adds the same reorder functions as Flow Box.

**Good for:**

* Toolbars and tab bars that fill the screen width
* Split bars and team panels
* Rows you want to reorder at runtime

## Set It Up

1. Drag **Fill Flow** from the palette.
2. Pick **Orientation**.
3. Drop children in and set each one's **Fill Weight**. Two children at 1 and 2 split the space one third, two thirds.
4. Tick **Stretch Cross Axis** to make a child fill the full height too.

## Tips & Gotchas

* Use **Move Child** and **Swap Children** to reorder at runtime.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | EOrientation | `Orient_Horizontal` | Horizontal = a single row, fill weight shares width. Vertical = a single column, fill weight shares height. |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Fill Weight` | Float | `0` | Main-axis fill weight. 0 = don't fill, take only desired size (alongside Padding/alignment). Greater than 0 = share remaining main-axis space proportionally with other fill-weighted siblings. |
| `Stretch Cross Axis` | Boolean | `false` | If true, this child stretches to fill the panel's full cross-axis extent (height in a horizontal flow, width in a vertical one), independent of FillWeight. |
| `Padding` | Margin |  |  |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` | Used only when bStretchCrossAxis is false. |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` | Used only when bStretchCrossAxis is false. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Fill Flow Slot(Integer Child Index)` | UMGGrouperFillFlowSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. |
| `Move Child(Integer From Index, Integer To Index)` | Boolean | Moves the child at FromIndex to ToIndex, shifting everything in between. Returns false if either index is out of range. |
| `Swap Children(Integer Index A, Integer Index B)` | Boolean | Swaps the children at IndexA and IndexB. Returns false if either index is out of range. |
| `Refresh Layout()` |  | Recomputes orientation immediately - call after changing Orientation at runtime via Blueprint/C++. Note: changing Orientation after construction requires a full slot rebuild, since SHorizontalBox/SVerticalBox are different underlying widget types, not one type with a flag. |

## See Also

* [Flow Box](../layout/flow-box.md)
