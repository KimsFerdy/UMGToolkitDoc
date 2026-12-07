# Analog Cursor

**A cursor you move from a gamepad stick that clicks real widgets and the 3D world, no mouse needed.**

![Analog Cursor](../docs-assets/analog-cursor.gif)

You give it a position, it sends real mouse events at that spot through the same path a physical mouse uses. Every widget hovers and clicks like normal, even ones built only for the mouse. **Get World Hit Result** traces into the 3D world from the cursor, and works with no mouse plugged in.

**Good for:**

* Gamepad support for mouse-first menus
* Couch co-op with a cursor per player
* Console-style cursor navigation

## Set It Up

1. Drag **Analog Cursor** into a full-screen Canvas slot.
2. Drop an Image inside for the cursor graphic (optional).
3. Every frame, run your stick value through **Apply Radial Deadzone**, then call **Move Cursor By Input** with the result. Set **Speed** to your pixels per second times delta seconds.
4. On your confirm button, call **Press** on pressed and **Release** on released.

## Tips & Gotchas

* Run one enabled cursor per **User Index**. Two for the same user will fight.
* The cursor graphic never blocks clicks.
* Untick **Enabled** to stop events while keeping the graphic moving.
* **Lock To Screen** is on by default, so there is no need to clamp the position yourself. **Screen Edge Padding** stops the cursor short of the edge.
* Want to place the cursor directly, from touch or a D-pad step? Use **Set Cursor Position** instead.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Enabled` | Boolean | `true` | While false, position changes still move the on-screen visual (if any) but no pointer events reach UMG or the world - Press/Release become no-ops too. |
| `User Index` | Integer | `0` | Which local/Slate user this cursor acts as - 0 is the primary local player. Only relevant for local multiplayer. |
| `Lock To Screen` | Boolean | `true` | Keeps the cursor inside the game screen, however this widget is sized or placed. In the Designer preview it uses the widget's own box instead. |
| `Screen Edge Padding` | Float | `0` | How far inside the screen edge the cursor stops, in pixels. Only used while bLockToScreen is on. |
| `World Trace Channel` | Collision Channel | `ECC_Visibility` | Trace channel GetWorldHitResult uses. |
| `World Trace Distance` | Float | `100000` | How far GetWorldHitResult traces before giving up. |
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
| `Apply Radial Deadzone(Vector 2D Input, Float Deadzone = 0.20)` | Vector 2D | Removes small stick inputs and remaps the remaining magnitude to 0-1. @param Input The raw 2D stick input. @param Deadzone The input magnitude below which the output is zero; clamped to 0-1. @return The normalized input direction with its magnitude remapped outside the deadzone. *(pure)* *(static)* |
| `Set Cursor Position(Vector 2D New Local Position)` |  | Moves the cursor - NewLocalPosition is in this widget's own local space. Triggers a synthetic hover move (see class comment) once the position actually changes; safe to call every frame with an unchanged value, nothing extra is sent while stationary. |
| `Move Cursor By Input(Vector 2D Input, Float Speed)` |  | Moves the cursor by the input vector scaled by speed. @param Input The 2D movement input, such as a gamepad stick value. @param Speed The distance to move per unit of input for this call. |
| `Get Cursor Position()` | Vector 2D | Current cursor position, in this widget's own local space. *(pure)* |
| `Press()` |  | Presses (left-mouse-equivalent) at the current position - hovers/clicks whatever real UMG widget is currently there. No-op if already pressed or bEnabled is false. |
| `Release()` |  | Releases a press started by Press(). No-op if not currently pressed. |
| `Is Pressed()` | Boolean | True between a Press() and its matching Release(). *(pure)* |
| `Get World Hit Result(Hit Result Out Hit Result)` | Boolean | Returns false if there's no owning player yet, or nothing was hit within WorldTraceDistance. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Radial Menu](../radial/radial-menu.md)
