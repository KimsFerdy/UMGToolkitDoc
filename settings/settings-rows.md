# Settings Rows

**Nine ready-made options-menu rows, a label plus a control, all sharing one style.**

![Settings Rows](../docs-assets/settings-rows.gif)

Every option in a settings menu is a label next to a control. These rows are that, done once. Pick the row that fits the setting, set its **Label**, bind **On Value Changed**. They share one card style, so the whole menu matches.

**Good for:**

* Graphics, audio and control settings
* Game setup and lobby options
* Debug and cheat menus

![Same options screen, Card Background Style switched to Color and Accent Color changed, every row updating](../docs-assets/settings-rows-restyle.gif)

## Which Row to Use

| Value | Row | Looks like |
| --- | --- | --- |
| Bool | **Row Toggle** | A sliding switch |
| Bool | **Row Bool Button List** | Off / On buttons |
| Bool | **Row Bool Dropdown** | A dropdown with two options |
| Float | **Row Slider 01** | A slider with a value readout |
| Float | **Row Stepper** | `-` value `+` |
| Float | **Row Direct Input** | A number field |
| Int | **Row Slider Stepped** | A slider that snaps to whole steps |
| Int | **Row Int Button List** | A row of option buttons |
| Int | **Row Int Dropdown** | A dropdown |

Swapping a setting from one row to another in the same family keeps the same **Value** and **On Value Changed**, so it's a widget swap, not a rewire.

## Set It Up

1. Add a Vertical Box (or a Scroll Box) for your menu.
2. Drop a row in for each setting and set its **Label**.
3. Set the range or options (Min, Max, Step, option labels) on the row.
4. Bind **On Value Changed** and apply the setting.
5. When the menu opens, call **Refresh Value** with the current setting. It updates the row without firing On Value Changed, so you don't loop back into your own code.

## Styling

Every row shares:

* **Card Background Style**: None (default, see-through), Color (**Card Color**) or Image (**Card Image Brush**).
* **Accent Color** for the control.
* **Label Font** and **Label Color**.
* **Content Horizontal Alignment** / **Content Vertical Alignment** for where the control sits.

Rows also have their own Value, Caption or Option fonts where that text exists.

## Tips & Gotchas

* Switching Content Horizontal Alignment to or from Fill needs a rebuild (compile the Widget Blueprint). Switching between the other options updates live.
* Built on the [Button](button.md), [Toggle Switch](toggle-switch.md) and [Slider](slider.md) below.

## Reference

### Row Base (shared)

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Label` | Text |  |  |
| `Accent Color` | Linear Color | `White` |  |
| `Label Font` | Slate Font Info | `style default` |  |
| `Label Color` | Linear Color | `LabelColor` |  |
| `Card Background Style` | UMGGrouperRowBackgroundStyle | `None` |  |
| `Card Color` | Linear Color | `CardBackground` |  |
| `Card Image Brush` | Slate Brush |  |  |
| `Content Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` |  |
| `Content Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` |  |

### Bool Row (shared)

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Value` | Boolean | `false` |  |

#### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Value(Boolean New Value)` |  | Interactive setter - fires OnValueChanged. No-ops (does not refresh or broadcast) if bNewValue already matches bValue. |
| `Refresh Value(Boolean New Value)` |  | Silent setter for external sync (e.g. pushing a Reset-to-Preset value back in) - same no-op/refresh as SetValue, but never broadcasts OnValueChanged, so it can't loop back through a listener that reacts to user edits. |

#### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Value Changed` | `New Value` (Boolean) |  |

### Float Row (shared)

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Value` | Float | `0` |  |
| `Min Value` | Float | `0` |  |
| `Max Value` | Float | `1` |  |

#### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Value(Float New Value)` |  | Interactive setter - fires OnValueChanged. Clamps to [MinValue, MaxValue]; no-ops (does not refresh or broadcast) if the result doesn't actually change Value. |
| `Refresh Value(Float New Value)` |  | Silent setter for external sync (e.g. pushing a Reset-to-Preset value back in) - same clamp/refresh as SetValue, but never broadcasts OnValueChanged, so it can't loop back through a listener that reacts to user edits. |

#### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Value Changed` | `New Value` (Float) |  |

### Int Row (shared)

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Value` | Integer | `0` |  |
| `Min Value` | Integer | `0` |  |
| `Max Value` | Integer | `5` |  |

#### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Value(Integer New Value)` |  | Interactive setter - fires OnValueChanged. Clamps to [MinValue, MaxValue]; no-ops (does not refresh or broadcast) if the result doesn't actually change Value. |
| `Refresh Value(Integer New Value)` |  | Silent setter for external sync (e.g. pushing a Reset-to-Preset value back in) - same clamp/refresh as SetValue, but never broadcasts OnValueChanged, so it can't loop back through a listener that reacts to user edits. |

#### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Value Changed` | `New Value` (Integer) |  |

### Settings Rows

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Off Label` | Text | `FText::FromString(TEXT("Off"))` |  |
| `On Label` | Text | `FText::FromString(TEXT("On"))` |  |
| `Option Font` | Slate Font Info |  |  |
| `Option Color` | Linear Color |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `False Label` | Text | `FText::FromString(TEXT("Disabled"))` |  |
| `True Label` | Text | `FText::FromString(TEXT("Enabled"))` |  |
| `Value Font` | Slate Font Info |  |  |
| `Value Color` | Linear Color |  |  |
| `Option Font` | Slate Font Info |  |  |
| `Option Color` | Linear Color |  |  |
| `Option Min Size` | Vector 2D | `90, 0` |  |
| `Chip Background Style` | UMGGrouperRowBackgroundStyle | `Color` |  |
| `Chip Image Brush` | Slate Brush |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Show Min Max Labels` | Boolean | `true` |  |
| `Display Decimals` | Integer | `0` |  |
| `Value Font` | Slate Font Info |  |  |
| `Value Color` | Linear Color |  |  |
| `Caption Font` | Slate Font Info |  |  |
| `Caption Color` | Linear Color |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Step Size` | Float | `1` |  |
| `Display Decimals` | Integer | `0` |  |
| `Value Font` | Slate Font Info |  |  |
| `Value Color` | Linear Color |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Display Decimals` | Integer | `2` |  |
| `Value Font` | Slate Font Info |  |  |
| `Value Color` | Linear Color |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Show Step Numbers` | Boolean | `true` |  |
| `Value Font` | Slate Font Info |  |  |
| `Value Color` | Linear Color |  |  |
| `Caption Font` | Slate Font Info |  |  |
| `Caption Color` | Linear Color |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Option Font` | Slate Font Info |  |  |
| `Option Color` | Linear Color |  |  |

### Settings Rows

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Option Labels` | Array of Text |  |  |
| `Value Font` | Slate Font Info |  |  |
| `Value Color` | Linear Color |  |  |
| `Option Font` | Slate Font Info |  |  |
| `Option Color` | Linear Color |  |  |
| `Option Min Size` | Vector 2D | `90, 0` |  |
| `Chip Background Style` | UMGGrouperRowBackgroundStyle | `Color` |  |
| `Chip Image Brush` | Slate Brush |  |  |

### Data Types

#### UMGGrouperRowBackgroundStyle

| Value | What it means |
| --- | --- |
| `None` |  |
| `Color` |  |
| `Image` |  |

## See Also

* [Options Menu](../recipes/options-menu.md)
* [Toggle Switch](../settings/toggle-switch.md)
* [Slider](../settings/slider.md)
