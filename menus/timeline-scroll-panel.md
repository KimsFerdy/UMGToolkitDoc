# Timeline Scroll Panel

**A scrolling timeline where each child sits at its own time value.**

![Timeline Scroll Panel](../docs-assets/timeline-scroll.gif)

Each child has a **Time Value**, and the panel places it at that point along a scrolling track. Push markers above or below the line with the Slot Position Offset for a roadmap look.

**Good for:**

* Quest logs and story timelines
* Season and battle-pass tracks
* Patch note history

## Set It Up

1. Drag **Timeline Scroll Panel** from the palette.
2. Set **Orientation** and **Pixels Per Unit**.
3. Drop markers in. On each, set **Time Value** under Slot.
4. Use **Position Offset** to put cards above or below the line.

## Tips & Gotchas

* **Scroll To Widget** with Animate on glides to a marker.
* Set Orientation and Show Scroll Bar before the widget is built. Changing them later doesn't update yet (see [Known Limitations](../advanced/known-limitations.md)).

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | EOrientation | `Orient_Horizontal` | The scroll/timeline axis - also the axis TimeValue is measured along. The cross axis is fixed at BaselineOffset unless a slot nudges itself away from it via the inherited PositionOffset. |
| `Pixels Per Unit` | Float | `100` | Scale converting a slot's TimeValue into an actual pixel position along the main axis. |
| `Baseline Offset` | Float | `0` | Fixed cross-axis pixel position every child starts at (before its own PositionOffset nudge) - also where the baseline, if drawn, sits. |
| `Draw Baseline` | Boolean | `true` | Draws a single track line spanning the whole scrollable content - the one visual exception to this module's usual position-only rule, same precedent Radar Panel's own bDrawRangeRings already established. |
| `Baseline Color` | Linear Color | `1, 1, 1, 0.3` |  |
| `Baseline Thickness` | Float | `2` |  |
| `Show Scroll Bar` | Boolean | `true` | Whether the native scrollbar track is visible. Scrolling itself (wheel/drag) still works either way - this only hides the track/thumb. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Time Value` | Float | `0` | Position along the owning panel's own scroll/timeline axis, in the panel's own units - multiplied by the panel's PixelsPerUnit to get an actual pixel position. |
| `Position Offset` | Vector 2D | `ZeroVector` | Manual nudge applied on top of the panel's formula-computed position, in local panel space (pixels). *(from Grouper Slot)* |
| `Size Mode` | UMGGrouperSizeMode | `Fixed` | How this child's size is determined. See UMGGrouperSizeMode. Defaults to the owning panel's DefaultSizeMode when added. *(from Grouper Slot)* |
| `Size` | Vector 2D | `100, 100` | Used only when SizeMode is Fixed; ignored (the child's own desired size is used instead) when AutoSize. *(from Grouper Slot)* |
| `Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  *(from Grouper Slot)* |
| `Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  *(from Grouper Slot)* |
| `Z Order` | Integer | `0` | Z-order within the panel's underlying constraint canvas; higher draws on top. *(from Grouper Slot)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Timeline Slot(Integer Child Index)` | UMGGrouperTimelineSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. |
| `Refresh Layout()` |  | Recomputes every child's position immediately - call after changing PixelsPerUnit/BaselineOffset/Orientation at runtime via Blueprint/C++. |
| `Scroll To Time(Float In Time Value)` |  | Jumps the scroll position so InTimeValue sits at the start of the viewport. Immediate, not animated - SScrollBox's own SetScrollOffset has no animate option (use ScrollToWidget for an animated scroll to a specific marker instead). |
| `Scroll To Widget(Widget Content, Boolean Animate = true)` |  | Scrolls a specific child into view, optionally animated. |
| `Scroll To Start()` |  |  |
| `Scroll To End()` |  |  |
| `Get Scroll Offset()` | Float | Current scroll offset in Slate units along the main axis. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |
