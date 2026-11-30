# Layered Resource Bar

**Health and shield overlaid in the same bar.**

![Layered Resource Bar](../docs-assets/layered-resource-bar.gif)

Layers draw on top of each other in the same strip, first layer at the bottom. Give later layers a see-through brush so the ones below show. If a value goes over its max, an overflow strip lights up at the end.

**Good for:**

* Shield-over-health bars
* Armor plus HP
* Buffed stats that go past 100%

## Set It Up

1. Drag **Layered Resource Bar** from the palette.
2. Add **Layers** (Health first, then Shield). Set each one's brush, value and max.
3. Call **Set Layer Value** at runtime.

## Tips & Gotchas

* **On Layer Depleted** fires when a layer reaches 0.
* **Segment Count** draws tick lines across the bar, like "every 10 HP".

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Layers` | Array of UMGGrouperResourceLayer |  | Drawn in order, index 0 first/bottom, later layers on top. |
| `Bar Size` | Vector 2D | `300, 24` |  |
| `Track Brush` | Slate Brush |  | Backdrop drawn behind every layer. |
| `Segment Count` | Integer | `1` | How many even zones the bar is visually divided into - purely a reference ruler (e.g. "each zone is 10 HP"), not a functional/discrete-fill concept the way Radial Progress Bar's own SegmentCount is. 0 or 1 draws no divider lines at all. |
| `Segment Tick Color` | Linear Color | `0, 0, 0, 0.5` |  |
| `Segment Tick Thickness` | Float | `1` |  |
| `Overflow Brush` | Slate Brush |  | Can be a Material for a glow/pulse effect. |
| `Overflow Strip Width` | Float | `8` |  |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Layers(Array of UMGGrouperResourceLayer New Layers)` |  | Replaces the whole Layers array and repaints. |
| `Add Layer(Slate Brush Fill Brush, Float Value, Float Max Value)` | Integer | Appends a new layer and repaints. Returns its index. |
| `Remove Layer(Integer Layer Index)` |  | Removes the layer at LayerIndex. No-ops on an out-of-range index. |
| `Set Layer Value(Integer Layer Index, Float New Value)` |  | Runtime setter for one layer's own Value - the one you'll actually call every time the underlying value changes (e.g. SetLayerValue(0, CurrentHealth)). Necessary because a plain Blueprint "Set" on a BlueprintReadWrite UPROPERTY only writes memory, it doesn't push to the already-built Slate widget - same reason as every other runtime setter in this module. Also the only place OnLayerDepleted ever fires from. No-ops on an out-of-range LayerIndex. |
| `Get Layer Percent(Integer Layer Index)` | Float | How full LayerIndex's own fill reads, 0-1 (clamped - does not reflect overflow past 1). *(pure)* |
| `Is Layer Overflowing(Integer Layer Index)` | Boolean | Whether LayerIndex's own Value currently exceeds its MaxValue. *(pure)* |
| `Get Layer Data(Integer Layer Index)` | UMGGrouperResourceLayer |  *(pure)* |
| `Get Layer Count()` | Integer |  *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Layer Depleted` | `Layer Index` (Integer) | Fires once when a layer's Value reaches 0 via SetLayerValue - same "currently reached, not ever reached" convention as every other depletion-style event in this module (Stacked Bar's own OnBarDepleted). Only fires from SetLayerValue, never from a Designer edit. |

### Data Types

#### UMGGrouperResourceLayer

One resource value overlaid in a Layered Resource Bar's shared footprint - see Layers.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Fill Brush` | Slate Brush |  | Can be a Material, and should usually carry some transparency if you want an EARLIER layer to still show through it (e.g. a translucent Shield fill drawn over an opaque Health fill) - this widget draws layers in order with no forced blending of its own, same "the brush/material is the author's job" philosophy as every other fill in this module. |
| `Value` | Float | `100` | Current value, raw units (e.g. actual HP or shield charge) - not pre-normalized. |
| `Max Value` | Float | `100` | This layer's own normal maximum. Value can exceed it (see OverflowBrush) - that's what "overflow" means here. |

## See Also

* [Stacked Bar](../progress/stacked-bar.md)
