# Radial Menu

**A pie-slice selection wheel. Hover or click anywhere in a slice to pick it. Mouse, touch and gamepad.**

![Radial Menu](../docs-assets/radial-menu.gif)

Radial Menu is a [Circular Panel](../layout/circular-panel.md) that turns the whole disc into one control. The pie is split into one slice per child, and pointing anywhere in a slice hovers it, not just over the icon. It fires events and leaves the look to you.

**Good for:**

* Weapon and item wheels
* Emote and ping wheels
* Build menus and dialogue wheels

## Set It Up

1. Drag **Radial Menu** from the palette and center it.
2. Set **Radius**, **Start Angle** and **Sweep Angle** like a Circular Panel.
3. Add children: [Radial Arc Button](radial-arc-button.md) for drawn slices, [Radial Button](radial-button.md) for your own wedge art, or plain Images.
4. Bind **On Wedge Hovered** / **On Wedge Unhovered** for your highlight and **On Wedge Selected** for the pick.

## Gamepad

Every frame the wheel is open, call **Update Selection From Direction** with your stick's 2D value. When the player presses confirm, call **Confirm Selection**. This uses the same hover state as the mouse, so the same events fire.

Screen space has Y pointing down. If pushing up selects the bottom wedge, multiply the stick's Y by -1 first.

## Cancel

Set **Dead Zone Radius** to make the middle of the wheel a "cancel" area. Releasing there, or confirming with nothing hovered, fires **On Radial Menu Cancelled**.

## Reordering Wedges

Players can drag one wedge onto another. **On Wedge Dropped** gives you both indexes, and you swap the content yourself (for example with Set Content on the two buttons).

## Tips & Gotchas

* The wheel draws no highlight. Use **Get Wedge Widget** with the event's index and scale, tint or animate it.
* Wedge content is display only, so a Button inside a wedge won't get its own clicks. Use the wheel's events.
* Index 0 is the first child in the Hierarchy and indexes go around in order.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Dead Zone Radius` | Float | `0` | Distance from the panel's center, in pixels, below which a click/release/confirm counts as Cancel rather than resolving to the nearest wedge. 0 disables the dead zone entirely - every point on the disc, including dead-center, resolves to a wedge. |
| `Radius` | Float | `150` | Distance from the panel's center to each child's position, in pixels. *(from Circular Panel)* |
| `Start Angle` | Float | `0` | Angle of the first child, in degrees. 0 = directly right of center, 90 = directly below (standard screen-space convention, Y-down). *(from Circular Panel)* |
| `Sweep Angle` | Float | `360` | Total angle covered by all children, in degrees. 360 = full circle, 180 = hemisphere/half-circle, anything else = an arbitrary arc. *(from Circular Panel)* |
| `Clockwise` | Boolean | `true` | If true, children proceed clockwise from StartAngle; if false, counter-clockwise. *(from Circular Panel)* |
| `Wedge Margin Degrees` | Float | `0` | Angular gap, in degrees, subtracted symmetrically from each wedge's angular allocation before it's handed to that wedge's content - visible spacing between wedges. Only Radial Arc Button actually has a rendered angular span for this to shrink (a Radial Button rotates a flat image with no "span" concept, so this has no visible effect on one); everything else about this panel's placement math is unaffected. Expressed in degrees rather than pixels deliberately: since arc length = Radius * angle, the SAME small value here (e.g. 3-5) produces a proportionally larger pixel gap as Radius grows, so the ring still tiles evenly and reads as a clean circle at any size without retuning per-radius. Clamped internally to each wedge's own AngleStep, so an oversized value can never invert a wedge's arc (start angle crossing past its end angle) rather than just shrinking it to zero width. *(from Circular Panel)* |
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
| `Update Selection From Direction(Vector 2D Direction)` |  | Gamepad/analog-stick entry point: feed the stick's raw 2D axis value (e.g. from an Enhanced Input action) every frame the wheel is open. Resolves to a wedge via the exact same angle math the mouse-hover path uses, sharing the same "currently hovered" state, and fires OnWedgeHovered if the result changed. A near-zero Direction resolves to "nothing hovered", the stick equivalent of the mouse dead zone. Direction must already be in the same angle convention as StartAngle - standard screen-space, Y-down (see StartAngle). Many Enhanced Input 2D axis actions report +Y as "up"; if yours does, negate Y before passing it in here, or "push stick up" will select the wedge at the bottom of the wheel instead of the top. |
| `Confirm Selection()` |  | Confirms whatever wedge is currently hovered (via mouse or UpdateSelectionFromDirection) - fires OnWedgeSelected for it, or OnRadialMenuCancelled if nothing is currently hovered. The gamepad equivalent of a mouse click. |
| `Get Wedge Widget(Integer Wedge Index)` | Widget | One-hop convenience: GetChildAt(WedgeIndex) with bounds checking, for when all you actually want is the wedge's widget rather than juggling an index yourself - e.g. bind directly to OnWedgeHovered/OnWedgeSelected and call this with the event's own WedgeIndex to get straight to the widget you're about to highlight/act on. Returns nullptr if WedgeIndex is out of range (including INDEX_NONE, e.g. straight from an OnWedgeHovered call where nothing is hovered). *(pure)* |
| `Get Current Hovered Wedge Index()` | Integer | Whatever HandleWedgeHovered last resolved to (mouse or UpdateSelectionFromDirection) - INDEX_NONE if nothing is currently hovered. Query this directly instead of tracking OnWedgeHovered's value in your own variable if you just need the current state (e.g. from ConfirmSelection-adjacent logic). *(pure)* |
| `Refresh Layout()` |  | Recomputes the circular layout immediately - call after changing Radius/StartAngle/SweepAngle at runtime via Blueprint/C++. *(from Circular Panel)* |
| `Resolve Wedge Index From Angle(Float Cursor Angle Degrees)` | Integer | Resolves CursorAngleDegrees to a child index using this panel's current StartAngle/ SweepAngle/bClockwise/child count - the exact inverse of the position formula RearrangeChildren uses above. Returns INDEX_NONE if the angle falls outside the swept arc (only possible when SweepAngle < 360, i.e. a partial arc has a real gap between its two open ends), or if there are no children. Exposed publicly so any angle-based hit-test layer built on top of this panel (e.g. Radial Menu's own overlay, or Multi-Ring Radial Menu resolving a wedge once it already knows which ring) funnels through this one implementation - never duplicate this math elsewhere. *(pure)* *(from Circular Panel)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Wedge Hovered` | `Wedge Index` (Integer) | Fires when a wedge starts being hovered - mouse movement over the disc, or a different result from UpdateSelectionFromDirection. Always fires with a real wedge index (never INDEX_NONE); pairs with OnWedgeUnhovered below the same way Radial Button/RadialArcButton's own OnHovered/OnUnhovered do, so apply your highlight here and clear it there rather than checking for a sentinel value in one combined event. |
| `On Wedge Unhovered` | `Wedge Index` (Integer) | Fires when the previously-hovered wedge stops being hovered - moving to a different wedge, into the dead zone, off the disc entirely, or a stick returning to center. WedgeIndex is the wedge that was just left (always a real index, never INDEX_NONE). Clear whatever highlight you applied in OnWedgeHovered here. |
| `On Wedge Selected` | `Wedge Index` (Integer) | Fires on mouse click/release over a wedge (outside the dead zone), or when ConfirmSelection() is called while a wedge is currently hovered. |
| `On Radial Menu Cancelled` | - | Fires when a click/release lands inside the dead zone, or ConfirmSelection() is called while nothing is currently hovered. |
| `On Wedge Drag Detected` | `Wedge Index` (Integer) | Panel-level mirror of Radial Button/Radial Arc Button's own per-instance OnDragDetected/OnDragEnter/OnDragLeave/OnDropped - bind these here instead if you'd rather handle every wedge's drag events from one place (switching on WedgeIndex) than bind individually on each button. The two systems are independent and can coexist: a button's own events fire for drags on that specific button regardless of which panel (if any) it's in; these fire from the Radial Menu's own wedge-level angle-based hit-testing, for ANY wedge content (not just Radial Button/Radial Arc Button - even a plain Image wedge fires these). Fires once a press on a wedge moves past Slate's drag threshold - a drag has genuinely started from that wedge, as opposed to a click. Purely a notification; the drag is already underway by the time this fires. |
| `On Wedge Drag Enter` | `Wedge Index` (Integer), `Dragged Wedge Index` (Integer) | Fires while a drag (started from another wedge in this same Radial Menu) is hovering over WedgeIndex, before it's dropped - use for drop-target highlighting. DraggedWedgeIndex is the wedge the drag originated from. |
| `On Wedge Drag Leave` | `Wedge Index` (Integer), `Dragged Wedge Index` (Integer) | Fires when a drag (started from another wedge in this same Radial Menu) stops hovering over WedgeIndex without dropping there. |
| `On Wedge Dropped` | `Wedge Index` (Integer), `Dragged Wedge Index` (Integer) | Fires when a drag started from DraggedWedgeIndex is released over WedgeIndex - the primitive for reordering/swapping wedge content by drag (e.g. call SetContent on both wedges' widgets to swap them). Only fires for drags that originated from a wedge on this same Radial Menu; drops of anything else are ignored. |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Multi-Ring Radial Menu](../radial/multi-ring-radial-menu.md)
* [Radial Arc Button](../radial/radial-arc-button.md)
* [Weapon Wheel](../recipes/weapon-wheel.md)
