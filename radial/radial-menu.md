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

## Which Wedge Is Which

Wedges are the menu's children in Hierarchy order. **#0** sits at **Start Angle** (0 = right, 90 = down) and the rest follow clockwise, or counter-clockwise with **Clockwise** off. Each wedge owns the slice centered on it, and that slice is exactly what the mouse and stick test against.

Tick **Show Wedge Debug** to see it: every wedge's number and angle range, the slice edges, and a green arrow showing where #0 starts and which way the count goes. In Play it also shows the hovered wedge in yellow and the stick direction as a blue line. Turn it off before you ship.

## Choosing How Selection Works

**Selection Mode** decides how many wedges stay selected:

* **Single**: one at a time. Selecting another fires **On Wedge Deselected** for the old one.
* **Multi**: any number. Confirming a selected wedge again unselects it.

**Select Trigger** decides what turns a hover into a selection:

| Trigger | How it plays | Typical game |
| --- | --- | --- |
| **On Hover** | Hovering selects right away | Fast wheels: flick and close |
| **On Confirm** | Hover, then click or call **Confirm Selection** | Pick, confirm, close |
| **On Stick Release** | Flick the stick at a wedge, let go | Open, flick, release |

**On Wedge Selected** fires for every pick, so close the wheel from there. **On Selection Changed** fires once per change, handy for restyling every wedge from **Get Selected Wedges**. In Multi mode with On Hover, sweeping the stick selects every wedge it crosses.

## Gamepad

Every frame the wheel is open, call **Update Selection From Direction** with the stick's raw value. Leave **Input Y Points Up** on and pushing up picks the top wedge, no flipping needed. When the player confirms, call **Confirm Selection**. It shares the hover state with the mouse, so the same events fire.

For "hold a button, flick, release the button" wheels, tick **Keep Hover On Stick Center**. Otherwise the hover clears as the thumb leaves the stick, just before you confirm.

## Mouse Steering (GTA-style)

The cursor stays hidden and the mouse only steers a direction:

1. Turn off **Use Cursor Pointer**.
2. On the open key pressed: show the wheel and call **Reset Direction Input**.
3. Every frame: pass the mouse delta (Enhanced Input **Mouse XY 2D-Axis**) to **Update Selection From Mouse Delta**.
4. On the open key released: call **Confirm Selection**.

**Mouse Delta Sensitivity** sets how short a flick reaches a wedge.

## Cancel

Set **Dead Zone Radius** to make the middle of the wheel a "cancel" area. Releasing there, or confirming with nothing hovered, fires **On Radial Menu Cancelled**.

## Reordering Wedges

Players can drag one wedge onto another. **On Wedge Dropped** gives you both indexes, and you swap the content yourself (for example with Set Content on the two buttons).

## Tips & Gotchas

* The wheel draws no highlight. Use **Get Wedge Widget** with the event's index and scale, tint or animate it.
* Wedge content is display only, so a Button inside a wedge won't get its own clicks. Use the wheel's events.
* Index 0 is the first child in the Hierarchy and indexes go around in order. **Show Wedge Debug** shows the numbers.
* Call **Clear Selection** when the wheel opens if each opening should start with nothing selected.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Dead Zone Radius` | Float | `0` | Radius in pixels of a "cancel" area in the middle of the wheel. A click or release inside it fires OnRadialMenuCancelled. 0 = no cancel area. |
| `Stick Dead Zone` | Float | `0.25` | How far the stick has to be pushed (0-1) before it picks a wedge. Below this it counts as centered, so a drifting stick doesn't select anything. Also used for the virtual stick of UpdateSelectionFromMouseDelta. |
| `Input Y Points Up` | Boolean | `true` | Gamepad sticks and Unreal's mouse axes report +Y as up, but the wheel's angles are Y-down like the screen. Leave this on and pass raw stick values and mouse deltas straight in; turn it off only if your input is already Y-down. |
| `Selection Mode` | UMGGrouperRadialSelectionMode | `Single` | Single keeps one selected wedge (picking another drops the old one). Multi keeps any number, and confirming a selected wedge again unselects it. |
| `Select Trigger` | UMGGrouperRadialSelectTrigger | `OnConfirm` | What turns the hovered wedge into a selected one: On Hover (instantly), On Confirm (click or ConfirmSelection), or On Stick Release (the stick going back to center). |
| `Keep Hover On Stick Center` | Boolean | `false` | Keeps the last hovered wedge when the stick goes back to center instead of clearing it. Turn it on for "hold a button, flick, release the button" wheels, so the thumb leaving the stick doesn't lose the pick before ConfirmSelection. |
| `Use Cursor Pointer` | Boolean | `true` | Lets the visible mouse cursor (and touch) hover and click wedges. Turn it off for GTA-style wheels where the cursor is hidden and the mouse only steers through UpdateSelectionFromMouseDelta. |
| `Mouse Delta Sensitivity` | Float | `0.05` | How far one unit of mouse movement pushes the virtual stick in UpdateSelectionFromMouseDelta. Higher means a smaller flick picks a wedge. |
| `Radius` | Float | `150` | Distance from the panel's center to each child's position, in pixels. *(from Circular Panel)* |
| `Start Angle` | Float | `0` | Angle of the first child, in degrees. 0 = directly right of center, 90 = directly below (standard screen-space convention, Y-down). *(from Circular Panel)* |
| `Sweep Angle` | Float | `360` | Total angle covered by all children, in degrees. 360 = full circle, 180 = hemisphere/half-circle, anything else = an arbitrary arc. *(from Circular Panel)* |
| `Clockwise` | Boolean | `true` | If true, children proceed clockwise from StartAngle; if false, counter-clockwise. *(from Circular Panel)* |
| `Wedge Margin Degrees` | Float | `0` | Angular gap, in degrees, subtracted symmetrically from each wedge's angular allocation before it's handed to that wedge's content - visible spacing between wedges. Only Radial Arc Button actually has a rendered angular span for this to shrink (a Radial Button rotates a flat image with no "span" concept, so this has no visible effect on one); everything else about this panel's placement math is unaffected. Expressed in degrees rather than pixels deliberately: since arc length = Radius * angle, the SAME small value here (e.g. 3-5) produces a proportionally larger pixel gap as Radius grows, so the ring still tiles evenly and reads as a clean circle at any size without retuning per-radius. Clamped internally to each wedge's own AngleStep, so an oversized value can never invert a wedge's arc (start angle crossing past its end angle) rather than just shrinking it to zero width. *(from Circular Panel)* |
| `Show Wedge Debug` | Boolean | `false` | Draws every wedge's hierarchy index (#0, #1...), its start/end edges and angle range, and a green arrow showing where #0 starts and which way the count goes. On a Radial Menu it also highlights the hovered wedge and draws the last stick direction in blue. Works in the Designer and in PIE; turn it off for shipping. *(from Circular Panel)* |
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
| `Update Selection From Direction(Vector 2D Direction)` |  | Gamepad input: call it every frame the wheel is open with the stick's value. Pushing past StickDeadZone hovers the wedge the stick points at; letting the stick go back to center clears the hover (unless bKeepHoverOnStickCenter) and, in On Stick Release mode, selects the last hovered wedge.<br>`Direction`: Raw stick value, X right and Y up (Y down if bInputYPointsUp is off). |
| `Update Selection From Mouse Delta(Vector 2D Mouse Delta)` |  | GTA-style mouse steering: call it every frame the wheel is open with the mouse delta (Enhanced Input "Mouse XY 2D-Axis"). The deltas push a virtual stick that picks the wedge, so the cursor never touches the UI. Call ResetDirectionInput when the wheel opens and ConfirmSelection when the open key is released.<br>`Mouse Delta`: This frame's mouse movement, +Y up (Unreal's default). |
| `Reset Direction Input()` |  | Recenters the stick and the mouse virtual stick. Call it when the wheel opens so the last direction doesn't carry over. |
| `Confirm Selection()` |  | Confirms the hovered wedge: selects it (or unselects it in Multi mode if it was selected), or fires OnRadialMenuCancelled when nothing is hovered. Call it from a confirm button, or from the open key's release on hold-to-open wheels. |
| `Select Wedge(Integer Wedge Index)` |  | Selects a wedge from code, following SelectionMode (in Single mode the old one is dropped). Fires OnWedgeSelected.<br>`Wedge Index`: Hierarchy index of the wedge. Out-of-range indexes are ignored. |
| `Deselect Wedge(Integer Wedge Index)` |  | Unselects a wedge if it's selected, and fires OnWedgeDeselected.<br>`Wedge Index`: Hierarchy index of the wedge. |
| `Clear Selection()` |  | Unselects every wedge, firing OnWedgeDeselected for each one. Call it when the wheel opens if each opening should start fresh. |
| `Is Wedge Selected(Integer Wedge Index)` | Boolean | Checks whether a wedge is currently selected.<br>`Wedge Index`: Hierarchy index of the wedge.<br>Returns: True if it's selected. *(pure)* |
| `Get Selected Wedges()` | Array of Integer | Lists the selected wedges, mainly for Multi mode.<br>Returns: Selected wedge indexes, in the order they were selected. *(pure)* |
| `Get Selected Wedge()` | Integer | The selected wedge, for Single mode.<br>Returns: The selected wedge index (the first one in Multi mode), or -1 if nothing is selected. *(pure)* |
| `Get Wedge Widget(Integer Wedge Index)` | Widget | Gets a wedge's widget so you can highlight or change it, e.g. straight from an OnWedgeHovered index.<br>`Wedge Index`: Hierarchy index of the wedge.<br>Returns: The wedge widget, or None if the index is out of range (including -1). *(pure)* |
| `Get Current Hovered Wedge Index()` | Integer | The wedge hovered right now, by cursor, stick or mouse steering.<br>Returns: Its hierarchy index, or -1 if nothing is hovered. *(pure)* |
| `Refresh Layout()` |  | Recomputes the circular layout immediately - call after changing Radius/StartAngle/SweepAngle at runtime via Blueprint/C++. *(from Circular Panel)* |
| `Get Wedge Angle Range(Integer Wedge Index, Float Out Start Angle, Float Out End Angle)` | Boolean | Gets the slice of the circle a wedge owns. Wedges are split evenly in hierarchy order, and each one is centered on where its child sits, so layout and hit-testing both read from here and can't drift apart.<br>`Wedge Index`: Hierarchy index of the child.<br>`Out Start Angle`: Edge the wedge starts at, in degrees (screen-space, Y-down).<br>`Out End Angle`: Edge the wedge ends at, one step further in the panel's direction (lower than start when counter-clockwise).<br>Returns: False if WedgeIndex is out of range. *(pure)* *(from Circular Panel)* |
| `Resolve Wedge Index From Angle(Float Cursor Angle Degrees)` | Integer | Finds which wedge owns an angle by checking it against every wedge's range from GetWedgeAngleRange. Mouse, gamepad and the Multi-Ring menu all go through this one function.<br>`Cursor Angle Degrees`: Angle to test, any value (it gets wrapped), screen-space Y-down.<br>Returns: The wedge's hierarchy index, or INDEX_NONE if no wedge covers it (the open gap of a partial sweep, or no children). *(pure)* *(from Circular Panel)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Wedge Hovered` | `Wedge Index` (Integer) | Fires when a wedge starts being hovered, from the cursor, the stick or the mouse steering. Put your highlight on here and take it off in OnWedgeUnhovered. |
| `On Wedge Unhovered` | `Wedge Index` (Integer) | Fires when the hovered wedge stops being hovered: the pointer moved to another wedge, into the cancel area, off the wheel, or the stick went back to center (unless bKeepHoverOnStickCenter). |
| `On Wedge Selected` | `Wedge Index` (Integer) | Fires every time a wedge gets selected, by the SelectTrigger, a click, ConfirmSelection or SelectWedge. Confirming an already-selected wedge in Single mode fires it again, so "pick and close" always gets its event. |
| `On Wedge Deselected` | `Wedge Index` (Integer) | Fires when a wedge stops being selected: another one replaced it in Single mode, it was toggled off in Multi mode, or DeselectWedge / ClearSelection ran. |
| `On Selection Changed` | - | Fires once after any change to the selected set. Handy when you just restyle every wedge from GetSelectedWedges. |
| `On Radial Menu Cancelled` | - | Fires when a click or release lands in the cancel area (DeadZoneRadius), or ConfirmSelection runs with nothing hovered. Use it to close the wheel without a pick. |
| `On Wedge Drag Detected` | `Wedge Index` (Integer) | Fires when a press on a wedge turns into a drag. Works for any wedge content, even a plain Image. The drag is already underway when it fires. |
| `On Wedge Drag Enter` | `Wedge Index` (Integer), `Dragged Wedge Index` (Integer) | Fires when a drag from another wedge of this menu moves over WedgeIndex. Use it for drop-target highlighting. |
| `On Wedge Drag Leave` | `Wedge Index` (Integer), `Dragged Wedge Index` (Integer) | Fires when that drag moves off WedgeIndex without dropping. Clear the drop-target highlight here. |
| `On Wedge Dropped` | `Wedge Index` (Integer), `Dragged Wedge Index` (Integer) | Fires when a drag from DraggedWedgeIndex is released over WedgeIndex. Swap the two wedges' content here to let players reorder the wheel. Drags from anywhere else are ignored. |

### Data Types

#### UMGGrouperRadialSelectionMode

How many wedges a radial menu keeps selected at once.

| Value | What it means |
| --- | --- |
| `Single` | One wedge at a time. Selecting another one deselects the old one. |
| `Multi` | Any number of wedges. Confirming a selected wedge again deselects it (except in On Hover, where hovering only adds). |

#### UMGGrouperRadialSelectTrigger

What turns a hovered wedge into a selected one.

| Value | What it means |
| --- | --- |
| `On Hover` | The hovered wedge is selected right away. For fast wheels: flick and close. |
| `On Confirm` | Hover, then click or call ConfirmSelection (e.g. A button, or Tab released). |
| `On Stick Release` | Flick the stick at a wedge and let go: selected when the stick returns to center. The mouse cursor behaves like On Confirm here. |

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
