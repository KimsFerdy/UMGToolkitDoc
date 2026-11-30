# Drag-Drop Inventory Grid

**An inventory grid with drag and drop, stack merging, sorting, filtering and rarity borders.**

![Drag-Drop Inventory Grid](../docs-assets/inventory-grid.gif)

One widget draws the whole grid. Drag an item onto an empty slot and it moves. Onto the same item and the stacks merge, leftovers stay behind. Onto something else and they swap. You get the result in **On Item Dropped**.

**Good for:**

* RPG and survival inventories
* Stash and bank screens
* Loot screens

## Set It Up

1. Drag **Drag-Drop Inventory Grid** from the palette.
2. Set **Columns**, slot size and the slot brushes.
3. Fill **Rarity Tier Colors** (index 0 = common, 1 = rare...).
4. At runtime call **Add Item** when the player picks something up.

## Tips & Gotchas

* **Add Item** tops up existing stacks first, then fills empty slots. It returns -1 if nothing fit.
* **Set Category Filter** dims items that don't match instead of hiding them, so nothing jumps around.
* **Move Or Merge Or Swap** is callable directly, for an auto-sort button for example.
* **On Slot Clicked** tells you left from right click, for a context menu.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Slots` | Array of UMGGrouperInventorySlotData |  | Every slot in the grid, in row-major order - resize via SetGridSize rather than editing Slots.Num() directly so Columns/Slots stay consistent. |
| `Columns` | Integer | `6` | How many slots per row before wrapping to a new one. |
| `Slot Size` | Vector 2D | `64, 64` | Pixel footprint of one slot. |
| `Slot Spacing` | Float | `4` | Gap between adjacent slots, in pixels (both row and column gaps). |
| `Empty Slot Brush` | Slate Brush |  | Background brush for a slot with no item. |
| `Occupied Slot Brush` | Slate Brush |  | Background brush for a slot holding an item, drawn behind the rarity border and icon. |
| `Rarity Tier Colors` | Array of Linear Color |  | Indexed by a slot's own RarityTier - a colored border drawn just outside OccupiedSlotBrush, the classic "item rarity color" cue. A RarityTier beyond this array's length draws no border at all. |
| `Rarity Border Thickness` | Float | `2` | How far outside the slot's own edges the rarity border extends. |
| `Stack Count Font` | Slate Font Info |  |  |
| `Stack Count Color` | Linear Color | `White` |  |
| `Drag Hover Color` | Linear Color | `1, 1, 1, 0.25` | Tint drawn over whichever slot a drag is currently hovering, if that slot is a valid drop target. |
| `Active Category Filter` | Name | `NAME_None` | Only items whose own Category matches this are drawn at full opacity - see SetCategoryFilter. NAME_None (the default) disables filtering, every slot draws at full opacity. |
| `Filtered Slot Opacity` | Float | `0.3` | Opacity multiplier applied to a slot whose Category doesn't match ActiveCategoryFilter. Filtered-out slots are DIMMED, not hidden - their position never shifts, so you never lose track of where an item actually is. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Grid Size(Integer New Columns, Integer New Total Slot Count)` |  | Resizes the grid, preserving existing slot data where it still fits - shrinking truncates from the end, growing appends empty slots. |
| `Add Item(Name Item ID, Slate Brush Icon Brush, Integer Stack Count, Integer Max Stack Size, Integer Rarity Tier, Name Category, Text Display Name)` | Integer | Adds StackCount of ItemID to the grid: first tops up any existing slot already holding ItemID with room to spare, then places whatever's left into empty slots (splitting across more than one if a single MaxStackSize can't hold it all). Returns the FIRST slot index touched, or INDEX_NONE if nothing fit at all (the grid is completely full of other items). |
| `Remove Item(Integer Slot Index, Integer Count To Remove = -1)` | Boolean | Removes CountToRemove from SlotIndex's own stack (clearing it entirely if that empties or exceeds the stack, or if CountToRemove is negative - the default). Returns false if SlotIndex is out of range or already empty. |
| `Clear Slot(Integer Slot Index)` |  | Empties SlotIndex outright, regardless of its current stack. No-ops on an out-of-range index. |
| `Move Or Merge Or Swap(Integer From Slot Index, Integer To Slot Index)` | Boolean | Returns false if the indices are equal/out of range or FromSlotIndex is already empty (nothing to move). |
| `Set Category Filter(Name Category)` |  | Sets which Category draws at full opacity - see ActiveCategoryFilter/FilteredSlotOpacity. NAME_None shows everything at full opacity. |
| `Sort By Rarity Tier(Boolean Descending = true)` |  | Reorders Slots by RarityTier - empty slots always sort to the end regardless of direction. |
| `Sort By Stack Count(Boolean Descending = true)` |  | Reorders Slots by StackCount - empty slots always sort to the end regardless of direction. |
| `Find First Empty Slot()` | Integer | First slot with ItemID == NAME_None, or INDEX_NONE if the grid is completely full. *(pure)* |
| `Get Slot Data(Integer Slot Index)` | UMGGrouperInventorySlotData |  *(pure)* |
| `Get Slot Count()` | Integer |  *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Item Dropped` | `From Slot Index` (Integer), `To Slot Index` (Integer) | Fires after a drag-drop resolves - see MoveOrMergeOrSwap. |
| `On Slot Clicked` | `Slot Index` (Integer), `Button` (Key) | Fires when a slot is clicked without a drag being detected - e.g. open a tooltip/context menu. |

### Data Types

#### UMGGrouperInventorySlotData

One cell of a Drag-Drop Inventory Grid - see Slots. ItemID == NAME_None means the slot is empty.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Item ID` | Name | `NAME_None` | Identifies the item TYPE (not this specific stack) - two slots with the same ItemID are treated as the same item for merge purposes. NAME_None means this slot is empty. |
| `Icon Brush` | Slate Brush |  | Can be a Material, same as every other icon brush in this module. |
| `Stack Count` | Integer | `0` |  |
| `Max Stack Size` | Integer | `1` | How many of this item one slot can hold. 1 = non-stackable (the stack count number is never drawn). |
| `Rarity Tier` | Integer | `0` | Indexes into the owning grid's own RarityTierColors - see that property. |
| `Category` | Name | `NAME_None` | Used by SetCategoryFilter - purely a dev-defined tag (e.g. "Weapon", "Consumable"), this widget has no built-in category list. |
| `Display Name` | Text |  |  |

## See Also

* [Equipment Slots Ring](../inventory/equipment-slots-ring.md)
* [Inventory Screen](../recipes/inventory-screen.md)
