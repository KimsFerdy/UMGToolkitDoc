# Quick Ability Bar

**A hotbar that holds your own buttons and adds keybinds, cooldowns, charges and frames on top.**

![Quick Ability Bar](../docs-assets/quick-ability-bar.gif)

Drop your own widgets in (Buttons, your ability widgets, anything with hover effects or VFX) and the bar lays them out in slots. You keep full control of how each ability looks. The bar draws the hotbar parts every game needs on top: keybinds, a clock-wipe cooldown with a timer, charges, slot numbers and a ready flash, plus the bar background, slot frames and empty-slot art behind.

**Good for:**

* Action RPG hotbars
* MMO action bars
* Radial quick-slots for controllers
* Item belts

## Set It Up

1. Drag **Quick Ability Bar** from the palette.
2. Drop a widget in per ability (a Button with the icon as its style works well). Children fill slots in order; use a Spacer to leave a slot empty.
3. Set **Slot Count**, **Slot Size**, **Slot Spacing** and **Layout Style**.
4. Under **Slot Info**, give each slot its **Keybind** (or a **Keybind Icon**) and **Max Charges**.
5. Under **Art**, set **Bar Background**, **Slot Frame** and **Empty Slot Brush**. Box (9-slice) brushes stretch cleanly.
6. When an ability is used, call **Start Cooldown** (slot, seconds). The wipe, the timer and **On Cooldown Complete** take care of themselves.

## What Draws Where

| Layer | What | Set in |
| --- | --- | --- |
| Behind | Bar Background, Slot Frame, Empty Slot Brush | Art |
| Middle | Your widgets | The children |
| In front | Slot Frame Front, cooldown wipe and timer, ready flash, charges, keybind, slot numbers | Art, Cooldown, Keybind, Charges, Slot Numbers |

Every front part is optional, and keybind, charges and slot numbers each get a **Corner** and an **Offset**.

## Cooldowns

* **Start Cooldown** (slot, seconds) runs on game time, so pausing the game pauses it. The seconds show in the middle (**Show Cooldown Text**), with one decimal below **Decimals Below Seconds**.
* **Set Slot Cooldown Percent** drives the wipe by hand if your own ability system owns the timer.
* **Disable Slot On Cooldown** disables the slot widget so it can't be clicked until it's ready.
* **Ready Flash Brush** fades out over the slot when the cooldown ends. **Flash Slot** plays it any time, e.g. when a charge comes back.

## Tips & Gotchas

* Children are sized to **Slot Size**; their own Slot Size is ignored.
* **Cooldown Percent** in Slot Info previews the wipe right in the Designer.
* **Show Slot Numbers** draws 1-9, 0 on the slots, only on empty ones by default.
* Old 1.0 bars still load as **Quick Ability Bar (Legacy)**. New bars should use this one.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Slot Count` | Integer | `10` | Number of slots drawn, filled or empty. Grows to fit if there are more children than this. |
| `Layout Style` | UMGGrouperAbilityBarLayout | `Horizontal` |  |
| `Slot Size` | Vector 2D | `64, 64` | Size of every slot. Children are sized to it, so their own Slot Size is ignored. |
| `Slot Spacing` | Float | `6` |  |
| `Bar Padding` | Margin | `0` | Space between the bar background's edge and the slots. |
| `Grid Columns` | Integer | `5` |  |
| `Curve Radius` | Float | `150` |  |
| `Curve Arc Degrees` | Float | `360` |  |
| `Curve Start Angle` | Float | `-90` |  |
| `Clockwise` | Boolean | `true` |  |
| `Slot Info` | Array of UMGGrouperAbilityBarSlotInfo |  | Per-slot keybind, charges and preview cooldown. Resized to the slot count for you. |
| `Bar Background` | Slate Brush |  | Drawn behind the whole bar. Box (9-slice) works well for framed bars. |
| `Slot Frame` | Slate Brush |  | Drawn behind every slot, filled or empty. |
| `Slot Frame Front` | Slate Brush |  | Drawn on top of every slot's widget, for bevels and glass. |
| `Empty Slot Brush` | Slate Brush |  | Drawn in slots that have no widget. |
| `Cooldown Overlay Brush` | Slate Brush |  | Darkening wipe that shrinks clockwise from 12 o'clock as the cooldown runs out. Can be a Material. |
| `Show Cooldown Text` | Boolean | `true` | Shows the seconds left in the middle of the slot during a Start Cooldown. |
| `Cooldown Font` | Slate Font Info |  |  |
| `Cooldown Text Color` | Linear Color | `White` |  |
| `Decimals Below Seconds` | Float | `3` | Below this many seconds the timer shows one decimal (2.4), above it whole seconds (12). |
| `Disable Slot On Cooldown` | Boolean | `false` | Disables the slot's widget while it's on cooldown, so it can't be clicked. |
| `Ready Flash Brush` | Slate Brush |  | Drawn over the slot and faded out when a cooldown ends. Leave the image empty for no flash. |
| `Ready Flash Duration` | Float | `0.35` |  |
| `Keybind Corner` | UMGGrouperAbilityBarCorner | `BottomRight` |  |
| `Keybind Offset` | Vector 2D | `-3, -2` | Nudges the keybind from its corner, in pixels. |
| `Keybind Font` | Slate Font Info |  |  |
| `Keybind Color` | Linear Color | `White` |  |
| `Show Slot Numbers` | Boolean | `false` | Shows 1, 2 ... 9, 0 on the slots, like a number-row hotbar. |
| `Slot Number Corner` | UMGGrouperAbilityBarCorner | `Center` |  |
| `Slot Number Offset` | Vector 2D | `ZeroVector` |  |
| `Slot Number Font` | Slate Font Info |  |  |
| `Slot Number Color` | Linear Color | `1, 1, 1, 0.35` |  |
| `Slot Numbers On Empty Only` | Boolean | `true` | Only draw numbers on empty slots, the way most hotbars do. |
| `Charge Style` | UMGGrouperAbilityChargeStyle | `Pips` |  |
| `Charge Corner` | UMGGrouperAbilityBarCorner | `TopLeft` |  |
| `Charge Offset` | Vector 2D | `3, 3` |  |
| `Charge Pip Filled Brush` | Slate Brush |  |  |
| `Charge Pip Empty Brush` | Slate Brush |  |  |
| `Charge Pip Size` | Vector 2D | `7, 7` |  |
| `Charge Pip Spacing` | Float | `3` |  |
| `Charge Font` | Slate Font Info |  |  |
| `Charge Text Color` | Linear Color | `White` |  |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Start Cooldown(Integer Slot Index, Float Seconds)` |  | Starts a timed cooldown: the wipe and timer run on their own and On Cooldown Complete fires at the end. Uses game time, so pausing pauses it.<br>`Slot Index`: Slot to put on cooldown.<br>`Seconds`: How long it lasts. 0 or less clears it. |
| `Clear Cooldown(Integer Slot Index)` |  | Ends a slot's cooldown right away, firing On Cooldown Complete and the ready flash if it was cooling down.<br>`Slot Index`: Slot to clear. |
| `Set Slot Cooldown Percent(Integer Slot Index, Float Percent)` |  | Drives the cooldown wipe by hand, for when your own system owns the timer. Cancels a running Start Cooldown.<br>`Slot Index`: Slot to set.<br>`Percent`: Cooldown left, 1 = just used, 0 = ready. |
| `Get Cooldown Remaining(Integer Slot Index)` | Float | Seconds left on a Start Cooldown.<br>`Slot Index`: Slot to check.<br>Returns: Seconds left, 0 if it's not on a timed cooldown. *(pure)* |
| `Is Slot On Cooldown(Integer Slot Index)` | Boolean | Whether a slot is cooling down, timed or by hand.<br>`Slot Index`: Slot to check.<br>Returns: True while the wipe shows. *(pure)* |
| `Set Slot Charges(Integer Slot Index, Integer Current Charges)` |  | Sets how many charges a slot has right now. Fires On Charge Changed if it changed.<br>`Slot Index`: Slot to set.<br>`Current Charges`: New charge count, clamped to 0..Max Charges. |
| `Set Slot Keybind(Integer Slot Index, Text Keybind)` |  | Changes the text in a slot's keybind corner, e.g. after the player rebinds a key.<br>`Slot Index`: Slot to set.<br>`Keybind`: New label, empty for none. |
| `Flash Slot(Integer Slot Index)` |  | Plays the ready flash on a slot, e.g. when an ability gets a charge back.<br>`Slot Index`: Slot to flash. |
| `Get Slot Widget(Integer Slot Index)` | Widget | The widget sitting in a slot.<br>`Slot Index`: Slot to look up.<br>Returns: The child widget, or null for an empty slot. *(pure)* |
| `Get Effective Slot Count()` | Integer | How many slots the bar draws: Slot Count, or the number of children if that's bigger.<br>Returns: Number of slots. *(pure)* |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Cooldown Complete` | `Slot Index` (Integer) | Fires when a slot's cooldown runs out (Start Cooldown finishing, or the percent set back to 0). |
| `On Charge Changed` | `Slot Index` (Integer), `New Charges` (Integer) | Fires when a slot's charge count changes. |

### Data Types

#### UMGGrouperAbilityBarLayout

How a UMGGrouperQuickAbilityBar arranges its Slots.

| Value | What it means |
| --- | --- |
| `Horizontal` | A single row, left to right. |
| `Vertical` | A single column, top to bottom. |
| `Grid` | Rows x GridColumns, filled left-to-right then wrapping down, row-major. |
| `Radial` | Arranged around a circle/arc at CurveRadius from this widget's own center. |

#### UMGGrouperAbilityBarSlotInfo

Per-slot settings of a Quick Ability Bar: keybind, charges and a preview cooldown.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Keybind` | Text |  | Key shown in the slot's keybind corner, e.g. "Q" or "1". Empty for none. |
| `Keybind Icon` | Slate Brush |  | Key image (e.g. a gamepad button) drawn instead of the Keybind text when it has an image. |
| `Max Charges` | Integer | `1` | Charges at most. 1 shows nothing, more shows pips or a number. |
| `Current Charges` | Integer | `1` | Charges available right now. |
| `Cooldown Percent` | Float | `0` | Cooldown left as 0-1, for previewing the wipe in the Designer or driving it by hand. A running Start Cooldown overrides it. |

#### UMGGrouperAbilityBarCorner

Where a decoration (keybind, slot number, charges) sits inside its slot.

| Value | What it means |
| --- | --- |
| `Top Left` |  |
| `Top Center` |  |
| `Top Right` |  |
| `Center` |  |
| `Bottom Left` |  |
| `Bottom Center` |  |
| `Bottom Right` |  |

#### UMGGrouperAbilityChargeStyle

How a slot with more than one charge shows them.

| Value | What it means |
| --- | --- |
| `Pips` | A row of pip images. |
| `Number` | The charge count as text. |

## See Also

* [Radial Progress Bar](../progress/radial-progress-bar.md)
