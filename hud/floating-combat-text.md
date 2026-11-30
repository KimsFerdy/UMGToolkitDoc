# Floating Combat Text

**Damage and heal numbers at a world position. One call per hit.**

![Floating Combat Text](../docs-assets/floating-combat-text.gif)

Call **Spawn Combat Text** with where the hit happened, the text and a color. The number stays at that spot in the world as the camera moves, then expires after its lifetime. The rise-and-fade motion is yours, driven off **On Combat Text Added**.

**Good for:**

* Damage and heal numbers
* XP and gold pickups
* Status text like "Immune" or "Blocked"

## Set It Up

1. Drag **Floating Combat Text** into a full-screen Canvas slot.
2. Set **Font** and **Default Lifetime**.
3. On each hit, call **Spawn Combat Text** (World Location, Text, Color).

## Tips & Gotchas

* Stretch this widget over the whole screen (Canvas slot anchors at full stretch). It works out positions across the whole viewport.
* It keeps the spawn point, it doesn't follow a moving target. That's on purpose, numbers should stay where the hit was.
* For crits, pass a bigger icon or a different color.
* **Remove Combat Text** clears one early, for example when the target dies.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Font` | Slate Font Info |  |  |
| `Default Lifetime` | Float | `1` | Used by SpawnCombatText calls whose own LifetimeOverride is < 0. |
| `Expiry Grace Period` | Float | `0.5` | How many seconds a dismissing popup waits for RemoveCombatText before auto-removing itself anyway - same safety-net reasoning as Notification Feed's own RemovalGracePeriod. 0 removes on the very next tick after dismissing starts. |
| `Dismissing Opacity Multiplier` | Float | `0.5` | Flat opacity multiplier applied to a dismissing popup's whole text/icon - a static "it's going away" cue, useful even before an external tween is wired up, same reasoning as Notification Feed's own DismissingOpacityMultiplier. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Spawn Combat Text(Vector World Location, Text Text, Linear Color Color, Slate Brush Icon Brush, Vector 2D Icon Size, Float Lifetime Override = -1)` | Integer | Spawns a new popup at WorldLocation and returns its Handle - the one function you'll actually call per hit. LifetimeOverride < 0 (the default) uses DefaultLifetime instead. Fires OnCombatTextAdded. |
| `Remove Combat Text(Integer Handle)` |  | Removes the popup at Handle immediately - callable any time, always fires OnCombatTextRemoved directly (skips straight past dismissing, same as Notification Feed's own RemoveNotification) - e.g. instantly clear a target's floating numbers if it dies mid-flight. No-ops if Handle doesn't exist. |
| `Is Combat Text Valid(Integer Handle)` | Boolean | Whether Handle still refers to a live popup (dismissing or not). *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Combat Text Added` | `Handle` (Integer) | Fires right after a new popup is spawned, with its Handle - the cue to start a rise/arc/fade animation on it externally. |
| `On Combat Text Dismissed` | `Handle` (Integer) | Fires the moment a popup starts dismissing (its own Lifetime elapsed) - the cue to start an exit fade. Still on screen at this point; not actually gone until OnCombatTextRemoved. |
| `On Combat Text Removed` | `Handle` (Integer) | Fires once a popup is actually removed (the ExpiryGracePeriod fallback, or an explicit RemoveCombatText call) - final cleanup cue. |

## See Also

* [Notification Feed](../hud/notification-feed.md)
