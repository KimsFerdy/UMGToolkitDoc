# Dominance Radial

**A donut where every slice is a share of the total, so growing one shrinks the rest.**

![Dominance Radial](../docs-assets/dominance-radial.gif)

Each entry's slice is its value divided by the sum of all values. Raise one faction's influence and its slice grows while everyone else's shrinks, live. **On Dominant Entry Changed** fires when the leader flips.

**Good for:**

* Territory and map control
* Vote and market share
* Team score splits

## Set It Up

1. Drag **Dominance Radial** from the palette.
2. Add **Entries**, each with a brush and a starting value.
3. At runtime call **Set Entry Dominance**.

## Tips & Gotchas

* Change entries with **Add Entry** / **Remove Entry** / **Set Entries** at runtime, not a raw array node.
* All values 0 splits the ring equally.
* Inner Radius `0` makes it a pie instead of a donut.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Entries` | Array of UMGGrouperDominanceEntry |  |  |
| `Inner Radius` | Float | `60` |  |
| `Outer Radius` | Float | `100` |  |
| `Start Angle` | Float | `-90` | Angle entry 0 starts at, in degrees (standard screen-space convention, Y-down). |
| `Sweep Angle` | Float | `360` | Total angle the whole ring covers, in degrees. 360 = a full circle, less = a partial dial. |
| `Clockwise` | Boolean | `true` |  |
| `Arc Resolution` | Integer | `12` | Same meaning as ArcResolution. |
| `Segment Gap Degrees` | Float | `0` | Thin gap between neighboring entries' own arcs, in degrees - shrinks each entry's own span slightly rather than overlapping. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Get Entry Count()` | Integer | How many entries Entries currently has. *(pure)* |
| `Get Entry Share(Integer Entry Index)` | Float | This entry's current normalized share (0-1) as of the last visual refresh - see ComputeDominanceShares. 0 on an out-of-range EntryIndex. *(pure)* |
| `Set Entries(Array of UMGGrouperDominanceEntry New Entries)` |  |  |
| `Add Entry(UMGGrouperDominanceEntry New Entry)` | Integer | Appends NewEntry to Entries and rebuilds - returns its index. |
| `Remove Entry(Integer Entry Index)` |  | Removes the entry at EntryIndex and rebuilds - every remaining entry's own share renormalizes against the new (smaller) sum. No-ops on an out-of-range EntryIndex. |
| `Set Entry Dominance(Integer Entry Index, Float New Dominance Value)` |  | Runtime setter for one entry's DominanceValue - the one you'll actually call at runtime (e.g. SetEntryDominance(FactionIndex, FactionInfluence)). No rebuild, just recomputes every entry's own share/angle - necessary because a plain Blueprint "Set" on the array element only writes memory, same reason as every other runtime setter in this module. No-ops on an out-of-range EntryIndex. |
| `Set Entry Brush(Integer Entry Index, Slate Brush New Brush)` |  | Runtime setter for one entry's Brush - useful for state-driven recoloring. No-ops on an out-of-range EntryIndex. |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Dominant Entry Changed` | `Entry Index` (Integer) | Fires when the entry holding the largest share changes - e.g. a territory-control ring flipping which faction currently leads. Never fires for the "no entries" case (nothing to report an index for). |

### Data Types

#### UMGGrouperDominanceEntry

One entry of a Dominance Radial/Dominance Bar - see ComputeDominanceShares below for how DominanceValue becomes an on-screen share.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Brush` | Slate Brush |  | This entry's own visual band (arc wedge or bar segment). Can be a Material, same as every other fill brush in this module. |
| `Dominance Value` | Float | `1` | This entry's raw weight - NOT pre-normalized. Its actual on-screen share is DominanceValue / the sum of every entry's DominanceValue, so it moves relative to every other entry, not on its own fixed scale. |

## See Also

* [Dominance Bar](../progress/dominance-bar.md)
