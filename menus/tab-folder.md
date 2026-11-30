# Tab Folder / Accordion

**Collapsible sections with clickable headers. One switch picks "one open" or "any open".**

![Tab Folder / Accordion](../docs-assets/tab-folder.gif)

Each child is a section body, and its Slot gives it a header text and icon. Clicking a header opens or closes it. **Exclusive Expansion** on makes it a tab folder (only one open), off makes it an accordion.

**Good for:**

* Settings categories
* FAQ and codex pages
* Collapsible side panels

## Set It Up

1. Drag **Tab Folder** from the palette.
2. Drop a body widget in for each section (a Vertical Box works well).
3. On each, set **Header Text** and **Header Icon** under Slot.
4. Set **Header Brush** and **Header Expanded Brush**.

## Tips & Gotchas

* Sections snap open. Animate from **On Section Expanded** / **On Section Collapsed**.
* Open one from Blueprint with **Set Section Expanded**.
* Long section? Put a Scroll Box inside it.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Exclusive Expansion` | Boolean | `true` | If true (the default - "Tab Folder" behavior), expanding one section automatically collapses every other one, so at most one is ever open. If false ("Accordion" behavior), any number can be open at once. |
| `Header Brush` | Slate Brush |  | A section header's background brush while collapsed. Shared across every section - like every other Track/Fill-style brush pair in this module, this is panel-level, not per-section, for a consistent look across the whole stack. |
| `Header Expanded Brush` | Slate Brush |  | A section header's background brush while expanded. |
| `Header Padding` | Margin | `8` | Inset, in pixels, between a header's own edges and its icon/text content. |
| `Header Icon Text Spacing` | Float | `8` | Gap between a header's icon and its text, in pixels. |
| `Header Font` | Slate Font Info |  |  |
| `Header Color` | Linear Color | `White` |  |
| `Section Spacing` | Float | `4` | Gap below each section (header + body together), in pixels, before the next one starts. |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Header Text` | Text |  | Text drawn in this section's header. |
| `Header Icon` | Slate Brush |  | Icon drawn to the left of HeaderText. Leave unset for a text-only header. |
| `Is Expanded` | Boolean | `false` | Whether this section starts expanded. Toggle at runtime via SetSectionExpanded instead of editing this directly once the widget is built - see that function for why. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Section Count()` | Integer | How many sections this folder currently has. *(pure)* |
| `Is Section Expanded(Integer Section Index)` | Boolean | Whether the section at SectionIndex is currently expanded. Returns false for an out-of-range SectionIndex. *(pure)* |
| `Set Section Expanded(Integer Section Index, Boolean Expanded)` |  | Runtime setter for a section's expanded state - the one you'll call to open/close a section from Blueprint/C++ (clicking a header calls this internally too). Necessary because a plain Blueprint "Set" on bIsExpanded only writes memory, it doesn't push to the already-built Slate widgets - same reason as every other runtime setter in this module. No-ops on an out-of-range SectionIndex or if the section is already in the requested state. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Section Expanded` | `Section Index` (Integer) | Fires once a section finishes expanding - the cue to start an entrance animation for its body. In bExclusiveExpansion mode, also fires OnSectionCollapsed for whichever section this one just replaced. |
| `On Section Collapsed` | `Section Index` (Integer) | Fires once a section finishes collapsing (either toggled directly, or auto-collapsed by another section expanding in exclusive mode) - the cue to start an exit animation for its body. |

## See Also

* [Accordion Flow](../layout/accordion-flow.md)
