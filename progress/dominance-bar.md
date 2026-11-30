# Dominance Bar

**Same share math as Dominance Radial, as a straight tug-of-war bar.**

![Dominance Bar](../docs-assets/dominance-bar.gif)

One bar split into segments, each sized by its share of the total. Two entries make a tug-of-war capture bar. More make a stacked share bar.

**Good for:**

* Capture-point tug of war
* Team score splits
* Share bars in strategy UIs

## Set It Up

1. Drag **Dominance Bar** from the palette.
2. Add **Entries** with a brush and value each.
3. Call **Set Entry Dominance** at runtime.

## Tips & Gotchas

* Vertical fills from the bottom, entry 0 at the bottom.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Entries` | Array of UMGGrouperDominanceEntry |  |  |
| `Orientation` | EOrientation | `Orient_Horizontal` | Horizontal fills left to right; Vertical fills bottom to top. |
| `Bar Size` | Vector 2D | `300, 24` |  |
| `Segment Gap Pixels` | Float | `0` | Thin gap between neighboring entries' own segments, in pixels - shrinks each entry's own segment slightly rather than overlapping. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Entry Count()` | Integer | How many entries Entries currently has. *(pure)* |
| `Get Entry Share(Integer Entry Index)` | Float | This entry's current normalized share (0-1) - see ComputeDominanceShares. 0 on an out-of-range EntryIndex. *(pure)* |
| `Set Entries(Array of UMGGrouperDominanceEntry New Entries)` |  | Replaces the whole Entries array. |
| `Add Entry(UMGGrouperDominanceEntry New Entry)` | Integer | Appends NewEntry to Entries - returns its index. |
| `Remove Entry(Integer Entry Index)` |  | Removes the entry at EntryIndex - every remaining entry's own share renormalizes against the new (smaller) sum. No-ops on an out-of-range EntryIndex. |
| `Set Entry Dominance(Integer Entry Index, Float New Dominance Value)` |  | Runtime setter for one entry's DominanceValue - the one you'll actually call at runtime. No-ops on an out-of-range EntryIndex. |
| `Set Entry Brush(Integer Entry Index, Slate Brush New Brush)` |  | Runtime setter for one entry's Brush. No-ops on an out-of-range EntryIndex. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Dominant Entry Changed` | `Entry Index` (Integer) | Fires when the entry holding the largest share changes - same meaning as Dominance Radial's own identical event, e.g. a tug-of-war bar flipping which side currently leads. Never fires for the "no entries" case. |

### Data Types

#### UMGGrouperDominanceEntry

One entry of a Dominance Radial/Dominance Bar - see ComputeDominanceShares below for how DominanceValue becomes an on-screen share.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Brush` | Slate Brush |  | This entry's own visual band (arc wedge or bar segment). Can be a Material, same as every other fill brush in this module. |
| `Dominance Value` | Float | `1` | This entry's raw weight - NOT pre-normalized. Its actual on-screen share is DominanceValue / the sum of every entry's DominanceValue, so it moves relative to every other entry, not on its own fixed scale. |

## See Also

* [Dominance Radial](../progress/dominance-radial.md)
