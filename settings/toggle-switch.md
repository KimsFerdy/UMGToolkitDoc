# Toggle Switch

**A sliding iOS-style switch, or a classic checkbox, from one widget.**

![Toggle Switch](../docs-assets/toggle-switch.gif)

**Draw Style** picks Toggle Switch or Checkbox, same bool underneath. The knob position is its own property, so a tween can slide it smoothly instead of snapping.

**Good for:**

* Settings on/off options
* Filter toggles
* Anywhere a checkbox looks too plain

## Set It Up

1. Drag **Toggle Switch** from the palette.
2. Pick **Draw Style**.
3. Set **Track On Brush**, **Track Off Brush** and **Knob Brush** (or the checkbox brushes).
4. Bind **On Check State Changed**.

## Tips & Gotchas

* To animate the knob, tween **Set Knob Position Normalized** from 0 to 1 when it changes.
* **Set Checked** and **Toggle Checked** fire the event too, same as a click.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Is Checked` | Boolean | `false` |  |
| `Draw Style` | UMGGrouperToggleDrawStyle | `ToggleSwitch` |  |
| `Widget Size` | Vector 2D | `48, 24` | Overall footprint of the whole control - this is a fully custom-paint widget, so unlike Button there's no content to size around. |
| `Checked Box Brush` | Slate Brush |  |  |
| `Unchecked Box Brush` | Slate Brush |  |  |
| `Track On Brush` | Slate Brush |  |  |
| `Track Off Brush` | Slate Brush |  |  |
| `Knob Brush` | Slate Brush |  |  |
| `Knob Size` | Vector 2D | `20, 20` |  |
| `Track Padding` | Float | `2` | Gap between the track's own edge and the knob's travel range, in pixels. |
| `Knob Position Normalized` | Float | `0` | 0 = knob at the left/off end, 1 = knob at the right/on end. SetChecked snaps this instantly; drive it yourself (e.g. ToggleSwitch draw style only. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Checked(Boolean New Checked, Boolean Skip Snap Knob = false)` |  | Runtime setter for bIsChecked - the one you'll actually call from outside code (e.g. syncing to a settings value). Necessary because a plain Blueprint "Set" on a BlueprintReadWrite UPROPERTY only writes memory, it doesn't push to the already-built Slate widget - same reason as every other runtime setter in this module. Also the only place OnCheckStateChanged fires from (besides a click). Snaps KnobPositionNormalized to 0/1 unless bSkipSnapKnob is true (pass true if you're about to animate the knob yourself instead). |
| `Toggle Checked()` |  |  |
| `Set Knob Position Normalized(Float New Knob Position Normalized)` |  | Runtime setter for KnobPositionNormalized - see that property's own comment. Pure visual, does not itself change bIsChecked or fire OnCheckStateChanged. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Check State Changed` | `New Checked` (Boolean) | Fires after SetChecked/ToggleChecked/a click actually changes bIsChecked. |

### Data Types

#### UMGGrouperToggleDrawStyle

How a Toggle Switch draws its own bIsChecked state.

| Value | What it means |
| --- | --- |
| `Checkbox` | A single box that swaps between CheckedBoxBrush/UncheckedBoxBrush - the classic checkbox look. |
| `ToggleSwitch` | A track with a knob that sits at either end - the iOS-style sliding toggle look, a shape stock UMG has zero native support for at all. |
