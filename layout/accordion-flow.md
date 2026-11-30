# Accordion Flow

**A wrapping wall of tiles where tapping one grows it and the rest reflow around it.**

![Accordion Flow](../docs-assets/accordion-flow.gif)

Each tile has a collapsed size and an expanded size. Expand one and the wall reflows around it on its own. It's a [Flow Box](flow-box.md) underneath, so everything Flow Box does works here too.

**Good for:**

* Expandable photo galleries
* FAQ or codex tiles
* Card walls where the picked card grows

## Set It Up

1. Drag **Accordion Flow** from the palette.
2. Drop tiles in. On each, set **Collapsed Size** and **Expanded Size** under Slot.
3. At runtime, call **Set Tile Expanded** (for example from a button inside the tile).

## Tips & Gotchas

* Tiles snap to the new size. Animate the change yourself from **On Tile Expanded** / **On Tile Collapsed**.
* Edit Collapsed and Expanded Size, not the inherited Min and Max Size. The slot overwrites those.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | EOrientation | `Orient_Horizontal` | Horizontal = Super HBox behavior (wraps left-to-right). Vertical = Super VBox behavior (wraps top-to-bottom). *(from Flow Box)* |
| `Preferred Size` | Float | `500` | Size along the main axis at which children start wrapping to a new line/column. *(from Flow Box)* |
| `Line Gap` | Float | `8` | Gap between wrapped lines/columns, in pixels. *(from Flow Box)* |
| `Enable Scrolling` | Boolean | `false` | If true, wraps this panel's content in a scroll region so overflow scrolls instead of clipping/overflowing - no separate Scroll Box widget needed. *(from Flow Box)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Collapsed Size` | Float | `100` | Main-axis size while collapsed, in pixels (width if the owning panel's Orientation is Horizontal, height if Vertical - same axis convention as the inherited MinSize/MaxSize). |
| `Expanded Size` | Float | `300` | Main-axis size while expanded, in pixels. |
| `Is Expanded` | Boolean | `false` | Whether this tile starts expanded. Toggle at runtime via SetTileExpanded instead of editing this directly once the widget is built - see that function for why. |
| `Min Size` | Float | `0` | Minimum size along the panel's main axis (width if Orientation=Horizontal, height if Vertical), in pixels. 0 = no minimum. *(from Flow Box Slot)* |
| `Max Size` | Float | `0` | Maximum size along the panel's main axis, in pixels. 0 = no maximum. *(from Flow Box Slot)* |
| `Padding` | Margin |  |  *(from Flow Box Slot)* |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  *(from Flow Box Slot)* |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  *(from Flow Box Slot)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Accordion Flow Slot(Integer Tile Index)` | UMGGrouperAccordionFlowSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot - same role GetFlowBoxSlot plays for its own slot type. |
| `Is Tile Expanded(Integer Tile Index)` | Boolean | Whether the tile at TileIndex is currently expanded. Returns false for an out-of-range TileIndex. *(pure)* |
| `Set Tile Expanded(Integer Tile Index, Boolean Expanded)` |  | Runtime setter for a tile's expanded state - the one you'll call to grow/shrink a tile from Blueprint/C++. Necessary because a plain Blueprint "Set" on bIsExpanded only writes memory, it doesn't push to the already- built Slate widgets - same reason as every other runtime setter in this module. No-ops on an out-of-range TileIndex or if the tile is already in the requested state. |
| `Get Flow Box Slot(Integer Child Index)` | class UMGGrouperFlowBoxSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Flow Box)* |
| `Move Child(Integer From Index, Integer To Index)` | Boolean | Moves the child at FromIndex to ToIndex, shifting everything in between. Returns false if either index is out of range. The genuinely missing reorder primitive UMG's box panels lack - today this requires manual RemoveChild/AddChildAt gymnastics without this. *(from Flow Box)* |
| `Swap Children(Integer Index A, Integer Index B)` | Boolean | Swaps the children at IndexA and IndexB. Returns false if either index is out of range. *(from Flow Box)* |
| `Refresh Layout()` |  | Recomputes orientation/wrap settings immediately - call after changing Orientation/PreferredSize/LineGap at runtime via Blueprint/C++. *(from Flow Box)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Tile Expanded` | `Tile Index` (Integer) | Fires once a tile finishes expanding - the cue to start a grow animation for it. |
| `On Tile Collapsed` | `Tile Index` (Integer) | Fires once a tile finishes collapsing - the cue to start a shrink animation for it. |

## See Also

* [Flow Box](../layout/flow-box.md)
* [Tab Folder / Accordion](../menus/tab-folder.md)
