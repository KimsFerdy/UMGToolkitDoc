# Widget Helpers

Blueprint functions that work on a widget inside any UMGToolkit panel, without knowing which slot type it's in. Search for them in any Blueprint graph.

## Tips & Gotchas

* They return false (or empty) for widgets inside stock UMG panels.
* **Reparent Widget** moves a widget to another panel in one call.

## Reference

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Widget Size(Widget Target, Vector 2D New Size)` | Boolean | Sets Target's Size on whichever UMGGrouper slot type it's in. Works for Grouper Slot, Tree Slot, and Fill Flow Slot's cross-axis-stretch-off case. Does NOT apply to Flow Box Slot (sizing there is via MinSize/MaxSize clamps, not a direct Size - see SetWidgetSizeClamp) or to a FillFlow slot with bStretchCrossAxis true (its size is determined by the panel, not settable directly). Returns false if Target isn't in a UMGGrouper slot that supports direct sizing. *(static)* |
| `Get Widget Size(Widget Target, Vector 2D Out Size)` | Boolean | Reads Target's current Size from whichever UMGGrouper slot type it's in. Returns false (OutSize left at (0,0)) if Target isn't in a UMGGrouper slot, or its slot type has no direct Size concept. *(static)* |
| `Set Widget Size Clamp(Widget Target, Float Min Size, Float Max Size)` | Boolean | Sets MinSize/MaxSize on Target's slot if it's a Flow Box Slot - the clamp mechanism that slot type actually uses instead of a direct Size. Pass 0 for either bound to mean "no clamp" on that bound, matching the slot's own convention. Returns false if Target isn't in a Flow Box Slot specifically. *(static)* |
| `Set Widget Position Offset(Widget Target, Vector 2D New Offset)` | Boolean | Sets Target's PositionOffset on whichever UMGGrouper slot type it's in - the manual nudge applied on top of the owning panel's formula-computed position. Works for Grouper Slot and Tree Slot. Does NOT apply to Flow Box Slot or Fill Flow Slot - those are flow-based panels with no manual position concept; their children's positions are entirely determined by flow order, not settable directly. Returns false if Target isn't in a UMGGrouper slot that supports a position offset. *(static)* |
| `Get Widget Position Offset(Widget Target, Vector 2D Out Offset)` | Boolean | Reads Target's current PositionOffset from whichever UMGGrouper slot type it's in. Returns false (OutOffset left at (0,0)) if Target isn't in a slot that supports one. *(static)* |
| `Get Owning Grouper Panel(Widget Target)` | UMGGrouperPanelBase | Returns the UMGGrouper panel Target is a direct child of, or null if Target isn't a direct child of one (e.g. it's unparented, or its parent is a native UMG panel). *(static)* |
| `Reparent Widget(Widget Target, PanelWidget New Parent)` | Boolean | Removes Target from its current parent (if any) and adds it to NewParent. If NewParent is a UMGGrouper panel and Target's previous slot had a Size set, that Size is carried over to the new slot where the new slot type supports it; otherwise the new slot keeps its type's default. Returns false if Target or NewParent is null, or if NewParent refuses the child (e.g. it has reached a slot-count limit some panel types enforce - none of ours do today, but native UMG panels like a single-child container would). *(static)* |
