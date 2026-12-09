# Multi-Ring Radial Menu

**Several rings in one wheel, for example categories outside and items inside.**

![Multi-Ring Radial Menu](../docs-assets/multi-ring-menu.gif)

Each ring is a normal [Circular Panel](../layout/circular-panel.md) you drop inside this widget, each with its own Radius. The Multi-Ring menu sits on top and works out which ring and which slice you're pointing at. Every event gives you a **Ring Index** and a **Wedge Index**.

**Good for:**

* Two-level crafting menus
* Category > item wheels
* Nested dialogue wheels

## Set It Up

1. Drag **Multi-Ring Radial Menu** from the palette and center it.
2. Add one **Circular Panel** per ring, each with a different **Radius**.
3. Add wedges into each ring, like a normal Radial Menu.
4. Bind **On Wedge Selected** and read Ring Index and Wedge Index.

## Tips & Gotchas

* The border between two rings is halfway between their radii, worked out for you.
* Give every ring its own Radius. Two rings at the same Radius can't both be reached.
* The stick and mouse steering act on **Active Ring Index**. Switch it from your own input (for example a shoulder button). The cursor always picks the ring under it.
* Selection works like the [Radial Menu](radial-menu.md): **Selection Mode**, **Select Trigger** and the same functions, with each pick stored as a Ring Index + Wedge Index pair.
* Dragging from one ring onto another works. **On Wedge Dropped** gives the source and target ring.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Dead Zone Radius` | Float | `0` |  |
| `Active Ring Index` | Integer | `0` | Ring that stick and mouse-delta input act on. The cursor ignores it and picks the ring under it. |
| `Stick Dead Zone` | Float | `0.25` | How far the stick has to be pushed (0-1) before it picks a wedge. Below this it counts as centered. |
| `Input Y Points Up` | Boolean | `true` | Gamepad sticks and Unreal's mouse axes report +Y as up; leave this on and pass them in raw. Turn it off only if your input is already Y-down. |
| `Keep Hover On Stick Center` | Boolean | `false` | Keeps the last hovered wedge when the stick goes back to center, for "hold a button, flick, release the button" wheels. |
| `Use Cursor Pointer` | Boolean | `true` | Lets the visible mouse cursor hover and click wedges. Turn it off for GTA-style wheels steered only by UpdateSelectionFromMouseDelta. |
| `Mouse Delta Sensitivity` | Float | `0.05` | How far one unit of mouse movement pushes the virtual stick in UpdateSelectionFromMouseDelta. |
| `Selection Mode` | UMGGrouperRadialSelectionMode | `Single` | One selected wedge across all rings, or many. |
| `Select Trigger` | UMGGrouperRadialSelectTrigger | `OnConfirm` | What turns the hovered wedge into a selected one. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Resolve Ring Index From Distance(Float Distance From Center)` | Integer | Resolves DistanceFromCenter (pixels from this panel's own live center) to a RingIndex, using every direct child that is a Circular Panel, sorted by their own Radius ascending (not by Slot order - an author can add rings in any order). The boundary between two adjacent-by-radius rings is the midpoint of their two Radius values; the innermost ring's inner edge is DeadZoneRadius above; the outermost ring is unbounded (no outer cutoff - this deliberately matches Radial Menu's own lack of one). Returns INDEX_NONE if inside the dead zone, or if there are no Circular Panel children at all. Exposed publicly, BlueprintPure, so the hit-test overlay and this panel's own methods share the one implementation - never duplicate this math elsewhere. *(pure)* |
| `Get Ring Widget(Integer Ring Index)` | UMGGrouperCircularPanel | GetChildAt(RingIndex) cast to Circular Panel, with bounds/type checking - nullptr if RingIndex is out of range or that child isn't a Circular Panel. *(pure)* |
| `Get Wedge Widget(Integer Ring Index, Integer Wedge Index)` | Widget | GetRingWidget(RingIndex)'s own GetChildAt(WedgeIndex) - nullptr if either index is invalid or RingIndex isn't a Circular Panel. *(pure)* |
| `Get Current Hovered Ring Index()` | Integer | Whatever HandleWedgeHovered last resolved to - INDEX_NONE if nothing is currently hovered. *(pure)* |
| `Get Current Hovered Wedge Index()` | Integer | Whatever HandleWedgeHovered last resolved to - INDEX_NONE if nothing is currently hovered. *(pure)* |
| `Update Selection From Direction(Vector 2D Direction)` |  | Stick input for the ring at ActiveRingIndex. Same behavior as the Radial Menu's UpdateSelectionFromDirection.<br>`Direction`: Raw stick axis, X right, Y up (or Y down if bInputYPointsUp is off). |
| `Update Selection From Mouse Delta(Vector 2D Mouse Delta)` |  | GTA-style mouse steering for the ring at ActiveRingIndex: mouse deltas build a virtual stick, the cursor never touches the UI.<br>`Mouse Delta`: This frame's mouse movement, +Y up (Unreal's default). |
| `Reset Direction Input()` |  | Recenters the stick/mouse virtual direction. Call it when the wheel opens. |
| `Confirm Selection()` |  | Confirms the hovered wedge: selects it (or toggles it off in Multi mode), or fires OnMultiRingCancelled if nothing is hovered. |
| `Select Wedge(Integer Ring Index, Integer Wedge Index)` |  | Selects a wedge by hand, following SelectionMode. Fires OnWedgeSelected.<br>`Ring Index`: Ring the wedge is in.<br>`Wedge Index`: Wedge inside that ring. Invalid pairs are ignored. |
| `Deselect Wedge(Integer Ring Index, Integer Wedge Index)` |  | Deselects a wedge if it's selected. Fires OnWedgeDeselected.<br>`Ring Index`: Ring the wedge is in.<br>`Wedge Index`: Wedge inside that ring. |
| `Clear Selection()` |  | Deselects every wedge in every ring, firing OnWedgeDeselected for each. |
| `Is Wedge Selected(Integer Ring Index, Integer Wedge Index)` | Boolean | `Ring Index`: Ring the wedge is in.<br>`Wedge Index`: Wedge inside that ring.<br>Returns: True if that wedge is currently selected. *(pure)* |
| `Get Selected Wedges()` | Array of UMGGrouperRingWedge | Returns: Every selected (Ring, Wedge) pair, in the order they were selected. *(pure)* |
| `Get Selected Wedge()` | UMGGrouperRingWedge | Returns: The selected pair for Single mode (the first one in Multi), or (-1, -1) if nothing is selected. *(pure)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Wedge Hovered` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Unhovered` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Selected` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Deselected` | `Ring Index` (Integer), `Wedge Index` (Integer) | Fires when a wedge stops being selected (replaced in Single mode, toggled off in Multi, or DeselectWedge/ClearSelection). |
| `On Selection Changed` | - | Fires once after any change to the selected set. |
| `On Multi Ring Cancelled` | - |  |
| `On Wedge Drag Detected` | `Ring Index` (Integer), `Wedge Index` (Integer) |  |
| `On Wedge Drag Enter` | `Ring Index` (Integer), `Wedge Index` (Integer), `Source Ring Index` (Integer), `Source Wedge Index` (Integer) |  |
| `On Wedge Drag Leave` | `Ring Index` (Integer), `Wedge Index` (Integer), `Source Ring Index` (Integer), `Source Wedge Index` (Integer) |  |
| `On Wedge Dropped` | `Ring Index` (Integer), `Wedge Index` (Integer), `Source Ring Index` (Integer), `Source Wedge Index` (Integer) |  |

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

#### UMGGrouperRingWedge

One wedge inside a Multi-Ring Radial Menu: which ring, and which wedge in that ring.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Ring Index` | Integer | `INDEX_NONE` |  |
| `Wedge Index` | Integer | `INDEX_NONE` |  |

## See Also

* [Radial Menu](../radial/radial-menu.md)
