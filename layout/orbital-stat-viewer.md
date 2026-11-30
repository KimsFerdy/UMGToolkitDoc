# Orbital Stat Viewer

**A center portrait with stat icons slowly orbiting around it.**

![Orbital Stat Viewer](../docs-assets/orbital-stat-viewer.gif)

The first child is the center piece and stays put. Every child after it orbits around it at a steady speed. It's the RPG character-sheet centerpiece without any animation work.

**Good for:**

* Character sheets
* Loading screens with some personality
* Showing a unit with its buffs around it

## Set It Up

1. Drag **Orbital Stat Viewer** from the palette.
2. Add the portrait first. It's the center.
3. Add stat icons after it. They orbit.
4. Set **Radius** and **Orbit Speed Degrees Per Second**. Negative spins the other way.

## Tips & Gotchas

* Untick **Auto Orbit** to pause without losing your speed setting.
* Change speed at runtime with **Set Orbit Speed**.
* The children don't rotate, only their positions do, so text stays readable.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Radius` | Float | `150` | Distance from the panel's true center to each orbiting stat, in pixels. |
| `Start Angle` | Float | `-90` | Angle of the first orbiting stat, in degrees. 0 = directly right of center, 90 = directly below (standard screen-space convention, Y-down). |
| `Clockwise` | Boolean | `true` | If true, stats orbit clockwise; if false, counter-clockwise. |
| `Orbit Speed Degrees Per Second` | Float | `20` | Degrees per second the whole ring advances. Negative reverses direction. 0 leaves the ring static at its current angle without needing bAutoOrbit toggled off. |
| `Auto Orbit` | Boolean | `true` | Pause/resume the orbit without needing to zero/restore OrbitSpeedDegreesPerSecond. |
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
| `Refresh Layout()` |  | Recomputes the layout immediately - call after changing Radius/StartAngle at runtime via Blueprint/C++, same convenience as RefreshLayout. |
| `Set Orbit Speed(Float New Speed Degrees Per Second)` |  | Runtime setter for OrbitSpeedDegreesPerSecond - a plain Blueprint "Set" works here too (the Tick driver reads it fresh every frame regardless, same exception Presenter's own WorldTargetLocation has), but this exists for parity/discoverability. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Data Types

#### UMGGrouperSizeMode

Controls whether a child's size in a UMGGrouper panel is dictated by the slot's own Size value, or by the child widget's own desired size. Shared by every UMGGrouper panel/slot so size behavior means the same thing everywhere in this module, the same way PositionOffset means the same thing everywhere regardless of which shape's formula computed the base position.

| Value | What it means |
| --- | --- |
| `Fixed` | Slot->Size is authoritative; the child stretches or clips to exactly that size. |
| `AutoSize` | The child's own GetDesiredSize() wins; Slot->Size is ignored. |

## See Also

* [Circular Panel](../layout/circular-panel.md)
