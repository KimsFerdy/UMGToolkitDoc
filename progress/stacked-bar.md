# Stacked Bar

**Several full health bars stacked behind each other, drained one at a time.**

![Stacked Bar](../docs-assets/stacked-bar.gif)

The boss-with-three-health-bars look. You give it the real total value, and it drains bar 0, then bar 1, and so on. The bars still waiting peek out behind the active one.

**Good for:**

* Multi-phase boss health
* Shield layers
* Combo or overdrive stacks

## Set It Up

1. Drag **Stacked Bar** from the palette.
2. Set **Bar Count** and **Max Value Per Bar**.
3. Set **Fill Brush** and **Track Brush** for the active bar and **Stack Brush** for the waiting ones.
4. Call **Set Current Value** with the real total (say 2500 HP).

## Tips & Gotchas

* **On Bar Depleted** fires once for each bar that empties. Trigger the boss phase change there.
* **Stack Offset Per Bar** and **Max Visible Stack Depth** control the peek.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Orientation` | UMGGrouperStackedBarOrientation | `Horizontal` | Which axis the active bar fills along. Independent of BarSize - set both consistently for the look you want (e.g. a wide, short BarSize for Horizontal; a narrow, tall one for Vertical). |
| `Bar Size` | Vector 2D | `300, 24` | The pixel footprint of ONE bar - every bar (the active one and every peeking one behind it) is drawn at this same size. |
| `Bar Count` | Integer | `3` | How many full bars make up the whole stack (the boss's total number of phases). |
| `Max Value Per Bar` | Float | `100` | How much value one bar holds - the whole stack's total capacity is BarCount * MaxValuePerBar. |
| `Current Value` | Float | `300` | Current total value across the whole stack, raw units (e.g. actual HP), not pre-normalized - bar 0 depletes first as this drops from BarCount*MaxValuePerBar down to 0, then bar 1, and so on. Call SetCurrentValue at runtime instead of editing this directly - see that function for why. |
| `Track Brush` | Slate Brush |  | Background band brush behind the active bar's own fill. |
| `Fill Brush` | Slate Brush |  | The active (currently depleting) bar's own fill brush. |
| `Stack Brush` | Slate Brush |  | Brush used for the still-full bars peeking out behind the active one - usually a muted/faded look distinct from FillBrush, so the active bar clearly reads as the one actually in play. |
| `Max Visible Stack Depth` | Integer | `3` | How many of the still-full bars behind the active one actually render, closest first - caps the draw cost (and visual clutter) for a large BarCount. Bars beyond this depth simply aren't drawn; there's no numeric "+N more" indicator. |
| `Stack Offset Per Bar` | Vector 2D | `6, 6` | Pixel offset applied per bar of peek depth (so the bar directly behind the active one sits at this offset, the next one at twice this offset, and so on) - creates the "stacked deck of cards" look. Expected to point down-and-right (positive X/Y); the active bar itself is always drawn at this widget's own origin, so a negative offset would draw peeking bars partly off the top/left edge. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Active Bar Index()` | Integer | Which bar is currently the one draining, derived from CurrentValue. *(pure)* |
| `Get Active Bar Fraction()` | Float | How full the currently-active bar is, 0-1. *(pure)* |
| `Set Current Value(Float New Value)` |  | Runtime setter for CurrentValue - the one you'll actually call every time the underlying value changes (e.g. SetCurrentValue(BossHealth)). Necessary because a plain Blueprint "Set" on a BlueprintReadWrite UPROPERTY only writes memory, it doesn't push to the already-built Slate widget - same reason as every other runtime setter in this module. Also the only place OnBarDepleted ever fires from. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Bar Depleted` | `Bar Index` (Integer) | Fires once for each bar SetCurrentValue's new value fully depletes that the old value hadn't - attach a phase-transition flash/sound here. Only fires forward (draining past a bar's threshold), never when healing back past one - same "currently reached, not ever reached" convention as every other segment-style event in this module. |

### Data Types

#### UMGGrouperStackedBarOrientation

Which axis a Stacked Bar's active bar fills along.

| Value | What it means |
| --- | --- |
| `Horizontal` | Fills left to right. |
| `Vertical` | Fills bottom to top. |

## See Also

* [Layered Resource Bar](../progress/layered-resource-bar.md)
