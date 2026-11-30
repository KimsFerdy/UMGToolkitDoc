# Leaderboard Ladder

**A ranked, scrolling list that numbers itself and gives the top ranks medals.**

![Leaderboard Ladder](../docs-assets/leaderboard.gif)

Each child is a row. The ladder adds the rank column for you: a badge image for the top ranks, a number for the rest. Highlight the player's own row so it stands out.

**Good for:**

* Leaderboards and scoreboards
* Race results
* Ranked lists of anything

## Set It Up

1. Drag **Leaderboard Ladder** from the palette.
2. Fill **Rank Badge Brushes** (index 0 = 1st place).
3. Add a row widget per entry, like a Player Card or a Horizontal Box.
4. Call **Set Slot Highlighted** on the local player's row.

## Tips & Gotchas

* **Rank Override** on a slot shows ties (two players both "2") without moving rows.
* **Scroll To Widget** jumps to the player's row.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Rank Badge Brushes` | Array of Slate Brush |  | Badge image shown instead of a plain rank number - index 0 is rank 1's badge, index 1 is rank 2's, etc. A rank beyond this array's length just shows its number instead (RankNumberFont/RankNumberColor). Leave empty to show numbers for every rank. |
| `Rank Number Font` | Slate Font Info |  |  |
| `Rank Number Color` | Linear Color | `White` |  |
| `Rank Column Size` | Vector 2D | `40, 40` | Fixed size reserved for the rank column (badge image or number), in pixels - every row's own content starts at the same X regardless of whether that particular row shows a badge or a plain number. |
| `Row Spacing` | Float | `4` | Gap below each row before the next one starts. |
| `Highlight Color` | Linear Color | `1, 0.85, 0.2, 0.15` | Background tint for a row with bIsHighlighted set - e.g. calling out the local player's own row in a long list. |
| `Show Scroll Bar` | Boolean | `true` | Whether the native scrollbar track is visible. Scrolling itself (wheel/drag) still works either way - this only hides the track/thumb. |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Is Highlighted` | Boolean | `false` | Tints this row's background to call it out - e.g. highlighting the local player's own row in a long list. |
| `Rank Override` | Integer | `-1` | Overrides the auto-computed rank (this row's own 1-based position in the list) for DISPLAY purposes only - e.g. two tied players both showing rank "2". -1 (the default) uses the auto-computed rank. Never affects this row's actual position in the list. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Leaderboard Slot(Integer Row Index)` | UMGGrouperLeaderboardSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. |
| `Get Displayed Rank(Integer Row Index)` | Integer | This row's currently DISPLAYED rank - RankOverride if set, otherwise its 1-based position in the list. |
| `Set Slot Highlighted(Integer Row Index, Boolean Highlighted)` |  | Marks/unmarks a row as highlighted and pushes the change live - the runtime-safe way to do this (a plain Blueprint "Set" on the slot's own bIsHighlighted only writes the variable in memory; it doesn't push to the already-built row visual on its own). |
| `Refresh Ladder()` |  | Forces a full row rebuild - every row's rank column is recomputed from scratch. Call after changing RankBadgeBrushes/RankColumnSize/RankNumberFont at runtime via Blueprint/C++. |
| `Scroll To Widget(Widget Content, Boolean Animate = true)` |  | Scrolls a specific row into view, optionally animated. |
| `Scroll To Start()` |  |  |
| `Scroll To End()` |  |  |

## See Also

* [Player Card](../inventory/player-card.md)
