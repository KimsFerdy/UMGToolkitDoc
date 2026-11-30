# Flow Box

**A box that wraps to a new line when it runs out of room, with reordering built in.**

![Flow Box](../docs-assets/flow-box.gif)

Stock UMG has a Wrap Box, but no way to reorder children or clamp their size. Flow Box wraps like a Wrap Box and adds **Move Child**, **Swap Children**, a min and max size per child, and optional scrolling.

**Good for:**

* Tag and filter chip rows
* Inventories that reflow when the window resizes
* Card hands you can reorder

## Set It Up

1. Drag **Flow Box** from the palette.
2. Pick **Orientation**: Horizontal wraps into new rows, Vertical into new columns.
3. Set **Preferred Size** (where it wraps) and **Line Gap**.
4. Drop children in. Use the Slot **Min Size** and **Max Size** to clamp them.

## Tips & Gotchas

* Tick **Enable Scrolling** instead of wrapping it in a Scroll Box.
* Min and Max Size can change at runtime and apply straight away.
* Need children to share space evenly instead of wrapping? Use [Fill Flow](fill-flow.md).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | EOrientation | `Orient_Horizontal` | Horizontal = Super HBox behavior (wraps left-to-right). Vertical = Super VBox behavior (wraps top-to-bottom). |
| `Preferred Size` | Float | `500` | Size along the main axis at which children start wrapping to a new line/column. |
| `Line Gap` | Float | `8` | Gap between wrapped lines/columns, in pixels. |
| `Enable Scrolling` | Boolean | `false` | If true, wraps this panel's content in a scroll region so overflow scrolls instead of clipping/overflowing - no separate Scroll Box widget needed. |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Min Size` | Float | `0` | Minimum size along the panel's main axis (width if Orientation=Horizontal, height if Vertical), in pixels. 0 = no minimum. |
| `Max Size` | Float | `0` | Maximum size along the panel's main axis, in pixels. 0 = no maximum. |
| `Padding` | Margin |  |  |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Flow Box Slot(Integer Child Index)` | class UMGGrouperFlowBoxSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. |
| `Move Child(Integer From Index, Integer To Index)` | Boolean | Moves the child at FromIndex to ToIndex, shifting everything in between. Returns false if either index is out of range. The genuinely missing reorder primitive UMG's box panels lack - today this requires manual RemoveChild/AddChildAt gymnastics without this. |
| `Swap Children(Integer Index A, Integer Index B)` | Boolean | Swaps the children at IndexA and IndexB. Returns false if either index is out of range. |
| `Refresh Layout()` |  | Recomputes orientation/wrap settings immediately - call after changing Orientation/PreferredSize/LineGap at runtime via Blueprint/C++. |

## See Also

* [Fill Flow](../layout/fill-flow.md)
* [Accordion Flow](../layout/accordion-flow.md)
