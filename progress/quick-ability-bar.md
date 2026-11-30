# Quick Ability Bar

**An ability bar with cooldown wipes, charge pips and keybinds, in four layouts.**

![Quick Ability Bar](../docs-assets/quick-ability-bar.gif)

One list of ability slots, four layouts: Horizontal, Vertical, Grid and Radial. Switching layout never touches your data. Each slot has a clock-wipe cooldown, charge pips and a keybind label.

**Good for:**

* Action and hotbars
* Radial quick-slots for controllers
* Item belts

## Set It Up

1. Drag **Quick Ability Bar** from the palette.
2. Add **Slots**: icon, keybind label, max charges.
3. Pick **Layout Style** and set **Slot Size** and **Slot Spacing**.
4. At runtime call **Set Slot Cooldown** (1 = just used, 0 = ready) and **Set Slot Charges**.

## Tips & Gotchas

* **On Cooldown Complete** fires once when a slot becomes ready. Flash it there.
* **On Charge Changed** fires whenever charges go up or down.
* Max Charges 1 hides the pips.
* The cooldown wipe expects roughly square slots.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Slots` | Array of UMGGrouperAbilitySlot |  | The bar's own abilities, in display order. |
| `Layout Style` | UMGGrouperAbilityBarLayout | `Horizontal` | How the slots are arranged. Switching this never requires touching any slot's own data. |
| `Slot Size` | Vector 2D | `64, 64` | Pixel footprint of each icon - every slot, regardless of LayoutStyle, is drawn at this same size. |
| `Slot Spacing` | Float | `8` | Gap between adjacent slots, in pixels. Horizontal/Vertical/Grid only (used for both row and column gaps in Grid). |
| `Grid Columns` | Integer | `4` | How many slots per row before wrapping to a new one. Grid only. |
| `Curve Radius` | Float | `150` | Distance from this widget's own center to each slot's own center. Radial only. |
| `Curve Arc Degrees` | Float | `360` | Total angle every slot is distributed across, in degrees - 360 wraps them into a full ring, less makes a partial fan. Radial only. |
| `Curve Start Angle` | Float | `-90` | Angle the first slot sits at, in degrees (standard screen-space convention, Y-down). Defaults to -90 (straight up). Radial only. |
| `Clockwise` | Boolean | `true` | If true, slots distribute clockwise from CurveStartAngle; if false, counter-clockwise. Radial only. |
| `Cooldown Overlay Brush` | Slate Brush |  | Brush covering the not-yet-recharged portion of an icon whose CooldownPercent is above 0. Can be a Material. |
| `Charge Pip Filled Brush` | Slate Brush |  | Brush for a lit (available) charge pip - pip index < CurrentCharges. Can be a Material. |
| `Charge Pip Empty Brush` | Slate Brush |  | Brush for an unlit (spent) charge pip - pip index >= CurrentCharges. Same Filled/Empty pairing convention as every other progress widget in this module (TrackBrush/FillBrush). |
| `Charge Pip Size` | Vector 2D | `8, 8` | Pixel size of each charge pip. |
| `Charge Pip Spacing` | Float | `4` | Gap between adjacent charge pips, in pixels. |
| `Keybind Font` | Slate Font Info |  | Font used for each slot's KeybindLabel. |
| `Keybind Color` | Linear Color | `White` | Color of every KeybindLabel. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Slot Count()` | Integer | How many entries Slots currently has. *(pure)* |
| `Set Slots(Array of UMGGrouperAbilitySlot New Slots)` |  | Replaces the whole Slots array and repaints. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes memory, it doesn't push to the already-built Slate widget - same reason as every other runtime setter in this module. |
| `Add Slot(UMGGrouperAbilitySlot New Slot)` | Integer | Appends NewSlot to Slots and repaints - returns its index. |
| `Remove Slot(Integer Slot Index)` |  | Removes the slot at SlotIndex and repaints. No-ops on an out-of-range SlotIndex. Shifts every later slot's index down by one. |
| `Set Slot Cooldown(Integer Slot Index, Float Cooldown Percent)` |  | Runtime setter for one slot's CooldownPercent - the one you'll call every time an ability is used/finishes recharging. No-ops on an out-of-range SlotIndex. |
| `Set Slot Charges(Integer Slot Index, Integer Current Charges)` |  | Runtime setter for one slot's CurrentCharges. No-ops on an out-of-range SlotIndex. |
| `Set Slot Icon(Integer Slot Index, Slate Brush New Icon)` |  | Runtime setter for one slot's IconBrush - useful for an ability that changes appearance (e.g. an upgraded/evolved form). No-ops on an out-of-range SlotIndex. |
| `Set Slot Keybind Label(Integer Slot Index, Text New Label)` |  | Runtime setter for one slot's KeybindLabel - useful for rebindable keys. No-ops on an out-of-range SlotIndex. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Cooldown Complete` | `Slot Index` (Integer) | Fires once when a slot's CooldownPercent reaches 0 from above 0 (the ability just became ready) - never fires continuously, and never fires from a plain Blueprint "Set", only from SetSlotCooldown. |
| `On Charge Changed` | `Slot Index` (Integer), `New Charges` (Integer) | Fires whenever a slot's CurrentCharges actually changes, either direction - compare against your own last-known value if you need to distinguish gaining vs. spending a charge. |

### Data Types

#### UMGGrouperAbilitySlot

One ability icon within a Quick Ability Bar - see Slots.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Icon Brush` | Slate Brush |  | The ability's own icon art. Can be a Material, same as everywhere else in this module. |
| `Keybind Label` | Text |  | Text drawn over the icon's corner (e.g. "Q", "1"). Left empty to skip the label for this one slot. |
| `Max Charges` | Integer | `1` | How many charges this ability has at most. 1 (the default) draws no charge pips at all - a normal single-cooldown ability. Greater than 1 shows CurrentCharges/MaxCharges as pips beneath the icon. |
| `Current Charges` | Integer | `1` | How many charges are currently available, 0 to MaxCharges. |
| `Cooldown Percent` | Float | `0` | How much cooldown remains, 1 = just used (icon fully covered by CooldownOverlayBrush), 0 = ready (no overlay at all) - the classic radial "clock wipe" that shrinks as the cooldown completes. |

#### UMGGrouperAbilityBarLayout

How a Quick Ability Bar arranges its Slots.

| Value | What it means |
| --- | --- |
| `Horizontal` | A single row, left to right. |
| `Vertical` | A single column, top to bottom. |
| `Grid` | Rows x GridColumns, filled left-to-right then wrapping down, row-major. |
| `Radial` | Arranged around a circle/arc at CurveRadius from this widget's own center. |

## See Also

* [Radial Progress Bar](../progress/radial-progress-bar.md)
