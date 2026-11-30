# Equipment Slots Ring

**A paper-doll screen: a body silhouette with gear slots around it.**

![Equipment Slots Ring](../docs-assets/equipment-slots-ring.gif)

Each slot sits at its own distance and angle from the body, like [Radar Panel](../layout/radar-panel.md). Slots with the same **Slot Type** can swap by drag, so two ring slots swap but a helmet can't go in the weapon slot.

**Good for:**

* Character equipment screens
* Vehicle or mech loadouts
* Gear pairing with the [Inventory Grid](inventory-grid.md)

## Set It Up

1. Drag **Equipment Slots Ring** from the palette.
2. Set **Body Silhouette Brush** and its size.
3. Add **Slots**: Slot Type (like `Head`), Distance, Angle and an empty icon.
4. At runtime call **Equip Item** and **Unequip Item**.

## Tips & Gotchas

* Moving items from the inventory into the ring is up to your game logic. Call **Equip Item** from your own drop handling.
* **Find Slot Index By Type** gets the slot index for a type like "Head".
* Rarity borders work the same as the Inventory Grid.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Slots` | Array of UMGGrouperEquipmentSlotData |  | Every attach point around the body silhouette. |
| `Body Silhouette Brush` | Slate Brush |  | Drawn at this widget's own center, behind every slot. Can be a Material, same as every other visual in this module. |
| `Body Silhouette Size` | Vector 2D | `200, 300` |  |
| `Max Radius` | Float | `180` | Distance from this widget's own center that Distance=1 maps to, in pixels - same meaning as Radar Panel's own MaxRadius. |
| `Start Angle` | Float | `-90` | Angle added to every slot's own Angle - same meaning as Radar Panel's own StartAngle. Defaults to -90 (straight up). |
| `Clockwise` | Boolean | `true` | If true, a slot's own positive Angle sweeps clockwise from StartAngle; if false, counter-clockwise. |
| `Slot Size` | Vector 2D | `48, 48` | Pixel footprint of every slot. |
| `Slot Background Brush` | Slate Brush |  | Background brush drawn behind every slot's own icon, empty or equipped alike. |
| `Rarity Tier Colors` | Array of Linear Color |  | Indexed by a slot's own RarityTier - a colored border drawn just outside SlotBackgroundBrush, same technique as Inventory Grid's own RarityTierColors. A RarityTier beyond this array's length draws no border. |
| `Rarity Border Thickness` | Float | `2` |  |
| `Drag Hover Color` | Linear Color | `1, 1, 1, 0.25` | Tint drawn over whichever slot a drag is currently hovering, if it's a valid (same-SlotType) drop target. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Equip Item(Integer Slot Index, Name Item ID, Slate Brush Icon Brush, Integer Rarity Tier, Text Display Name)` | Boolean | Fills SlotIndex with an equipped item, overwriting whatever was there before. Fires OnItemEquipped. No-ops (returns false) on an out-of-range index. |
| `Unequip Item(Integer Slot Index)` | Boolean | Clears SlotIndex back to its empty state. Fires OnItemUnequipped. No-ops (returns false) on an out-of-range or already-empty index. |
| `Swap Slots(Integer Slot Index A, Integer Slot Index B)` | Boolean | Fires OnSlotsSwapped. Also what every drag-drop between two of this ring's own slots resolves through. |
| `Find Slot Index By Type(Name Slot Type)` | Integer | First slot whose own SlotType matches, or INDEX_NONE if none do. *(pure)* |
| `Get Slot Data(Integer Slot Index)` | UMGGrouperEquipmentSlotData |  *(pure)* |
| `Get Slot Count()` | Integer |  *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Item Equipped` | `Slot Index` (Integer) | Fires after EquipItem successfully fills a slot. |
| `On Item Unequipped` | `Slot Index` (Integer) | Fires after UnequipItem successfully clears a slot. |
| `On Slots Swapped` | `Slot Index A` (Integer), `Slot Index B` (Integer) | Fires after a successful SwapSlots (drag-triggered or direct call). |
| `On Slot Clicked` | `Slot Index` (Integer), `Button` (Key) | Fires when a slot is clicked without a drag having been detected. |

### Data Types

#### UMGGrouperEquipmentSlotData

One attach point around a Equipment Slots Ring's body silhouette - see Slots.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Slot Type` | Name | `NAME_None` | Dev-defined slot type (e.g. "Head", "Chest", "Weapon", "Ring") - no built-in enum, since equipment taxonomies vary wildly per game. Two slots sharing the same SlotType are swappable with each other (e.g. give both ring slots SlotType "Ring" to allow swapping between them); different types never are, since this widget has no way to know that a helmet shouldn't go in the weapon slot. |
| `Distance` | Float | `0.8` | How far out from the body silhouette's own center this slot sits, 0-1 - 1 lands exactly at the owning ring's own MaxRadius. Same convention as Radar Panel's own Distance. |
| `Angle` | Float | `0` | Bearing this slot sits at, in degrees - added on top of the owning ring's own StartAngle, same convention as Radar Panel's own Angle. |
| `Empty Slot Icon` | Slate Brush |  | Drawn when nothing is equipped here - typically a dim silhouette of what kind of item goes in this slot (e.g. a faint helmet icon for a Head slot). |
| `Equipped Item Icon` | Slate Brush |  | Drawn instead of EmptySlotIcon while bIsEquipped is true. |
| `Is Equipped` | Boolean | `false` | Whether EquippedItemIcon (true) or EmptySlotIcon (false) currently draws. Set via EquipItem/UnequipItem rather than directly, so the rest of an equipped item's own data (ItemID, RarityTier, ...) stays consistent with it. |
| `Rarity Tier` | Integer | `0` | Indexes into the owning ring's own RarityTierColors - only meaningful while bIsEquipped is true. |
| `Item ID` | Name | `NAME_None` | Identifies the equipped item - NAME_None while bIsEquipped is false. |
| `Display Name` | Text |  |  |

## See Also

* [Drag-Drop Inventory Grid](../inventory/inventory-grid.md)
