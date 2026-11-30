# Tactical Formation Selector

**A pitch or map with player tokens you drag anywhere, plus one-call preset formations.**

![Tactical Formation Selector](../docs-assets/tactical-formation.gif)

Tokens aren't stuck to slots. Drag one anywhere on the pitch. **Apply Formation Preset** moves every token at once, so a formation button is one call. You supply the presets, the widget doesn't ship any.

**Good for:**

* Sports management formations
* Squad placement before a battle
* Tabletop and board setups

## Set It Up

1. Drag **Tactical Formation Selector** from the palette.
2. Set **Pitch Background Brush** and **Pitch Size**.
3. Add **Tokens**: icon, team color, label, position (0 to 1 on both axes).
4. For presets, keep arrays of positions and call **Apply Formation Preset**.

## Tips & Gotchas

* **On Token Moved** fires once per finished drag, not every frame.
* Untick **Allow Dragging** for a view-only display.
* **Snap To Grid** keeps it tidy.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Tokens` | Array of UMGGrouperFormationTokenData |  | Every token currently on the pitch. |
| `Pitch Background Brush` | Slate Brush |  | Drawn filling this widget's own top-left-anchored PitchSize area, behind every token. Can be a Material. |
| `Pitch Size` | Vector 2D | `600, 400` |  |
| `Token Size` | Vector 2D | `32, 32` |  |
| `Label Font` | Slate Font Info |  |  |
| `Label Color` | Linear Color | `White` |  |
| `Allow Dragging` | Boolean | `true` | If false, tokens are view-only - clicks still fire OnTokenClicked, but pressing and moving never repositions one. Useful for read-only formation displays (e.g. a scouting report). |
| `Snap To Grid` | Boolean | `false` | Snaps a dragged token's NormalizedPosition to a grid instead of following the cursor exactly - purely a tidiness aid, off by default. |
| `Grid Snap Size` | Float | `0.05` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Add Token(Name Token ID, Vector 2D Normalized Position, Slate Brush Icon Brush, Linear Color Team Color, Text Label)` | Integer | Appends a new token and repaints. Returns its index. |
| `Remove Token(Integer Token Index)` |  | Removes the token at TokenIndex. No-ops on an out-of-range index. |
| `Set Token Position(Integer Token Index, Vector 2D New Normalized Position)` | Boolean | Runtime setter for one token's own NormalizedPosition (clamped to 0-1) - what every completed drag resolves through too. Fires OnTokenMoved. No-ops on an out-of-range index. |
| `Apply Formation Preset(Array of Vector 2D Preset Positions)` |  | Snaps every token in Tokens (in order) to the matching entry in PresetPositions - the "select a formation" entry point. Extra PresetPositions entries beyond Tokens.Num() are ignored; if PresetPositions is shorter than Tokens, the remaining tokens keep their current position. Fires OnTokenMoved once for every token PresetPositions covers, regardless of whether its position actually changed - same "apply plus notify, no diffing" convention as a whole-array SetX elsewhere in this module. |
| `Get Token Data(Integer Token Index)` | UMGGrouperFormationTokenData |  *(pure)* |
| `Get Token Count()` | Integer |  *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Token Moved` | `Token Index` (Integer), `New Normalized Position` (Vector 2D) | Fires after a token's position actually changes - a completed drag, SetTokenPosition, or ApplyFormationPreset (once per token it touches). |
| `On Token Clicked` | `Token Index` (Integer), `Button` (Key) | Fires when a token is clicked without having been dragged. |

### Data Types

#### UMGGrouperFormationTokenData

One player/unit token on a Tactical Formation Selector's pitch - see Tokens.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Token ID` | Name | `NAME_None` |  |
| `Normalized Position` | Vector 2D | `0.5, 0.5` | Where this token sits on the pitch, 0-1 on both axes (0,0 = top-left corner, 1,1 = bottom-right) - NOT polar, unlike Radar Panel/Equipment Slots Ring, since a pitch is a free 2D area, not anatomically anchored to a center point. |
| `Icon Brush` | Slate Brush |  | Can be a Material, same as every other icon brush in this module. |
| `Team Color` | Linear Color | `White` | Multiplied into IconBrush's own tint - the usual way to tell two tokens apart at a glance (e.g. team A vs team B) without needing two separate brushes. |
| `Label` | Text |  | Drawn centered over the token - e.g. a jersey number or short name. |
