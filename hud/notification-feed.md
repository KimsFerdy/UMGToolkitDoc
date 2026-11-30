# Notification Feed

**Stacked toasts with an icon, title, message and an auto-dismiss bar.**

![Notification Feed](../docs-assets/notification-feed.gif)

**Add Notification** gives back a handle. The toast stays until its time runs out or you dismiss it. Dismissing doesn't remove it straight away: it fires **On Notification Dismissed** so your exit animation can play, then you call **Remove Notification** (or a grace timer does).

**Good for:**

* Achievement and unlock toasts
* Quest updates
* Chat and system messages

## Set It Up

1. Drag **Notification Feed** from the palette.
2. Set **Entry Size**, **Entry Spacing** and the brushes and fonts.
3. Call **Add Notification** (Icon, Title, Message, Duration). Duration 0 means it stays until dismissed.
4. Bind **On Notification Added** for your slide-in and **On Notification Dismissed** for your slide-out.

## Tips & Gotchas

* **Max Visible Notifications** pushes the oldest out when a new one arrives.
* **Stack From Top** picks which edge new toasts appear at.
* **Get Notification Visual Slot Index** tells you where a toast sits, for working out animation start points.
* Without exit animations it still works, the grace period removes dismissed toasts.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Entry Size` | Vector 2D | `320, 72` | Pixel footprint of every notification entry. |
| `Entry Spacing` | Float | `8` | Gap between adjacent entries, in pixels. |
| `Stack From Top` | Boolean | `true` | If true, the newest notification sits at this widget's own top edge and older ones stack downward away from it (a top-anchored feed). If false, the newest sits at the bottom edge and older ones stack upward. |
| `Max Visible Notifications` | Integer | `5` | How many notifications can be active (not yet dismissing) at once - adding one more past this evicts the oldest active entry through the same two-phase dismiss flow as a normal timeout. 0 disables the cap. |
| `Removal Grace Period` | Float | `2` | 0 removes on the very next tick after dismissing starts. |
| `Padding` | Float | `8` | Uniform inset, in pixels, between an entry's own edges and its icon/text content. |
| `Icon Size` | Vector 2D | `48, 48` | Pixel size of each entry's own icon, left-aligned and vertically centered. |
| `Entry Background Brush` | Slate Brush |  | Background card brush behind every entry. Can be a Material. |
| `Title Font` | Slate Font Info |  |  |
| `Title Color` | Linear Color | `White` |  |
| `Message Font` | Slate Font Info |  |  |
| `Message Color` | Linear Color | `0.8, 0.8, 0.8, 1` |  |
| `Progress Track Brush` | Slate Brush |  | Backdrop of the auto-dismiss countdown bar, drawn along an entry's own bottom edge. |
| `Progress Fill Brush` | Slate Brush |  | Depleting fill of the auto-dismiss countdown bar - shrinks from full width to nothing as ElapsedTime approaches Duration. Only drawn for entries with Duration > 0 that aren't dismissing yet. |
| `Progress Bar Height` | Float | `4` | Thickness of the countdown bar strip, in pixels. |
| `Dismissing Opacity Multiplier` | Float | `0.5` | Flat opacity multiplier applied to a dismissing entry's whole icon/text/background - a static visual cue that it's going away, useful even before any external tween is wired up to actually animate the exit. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Add Notification(Slate Brush Icon Brush, Text Title, Text Message, Float Duration)` | Integer | Adds a new notification and returns its Handle - the one function you'll actually call to show a toast. Fires OnNotificationAdded. |
| `Dismiss Notification(Integer Handle)` |  | No-ops if Handle doesn't exist or is already dismissing. |
| `Remove Notification(Integer Handle)` |  | Actually removes the notification at Handle and reflows the rest of the stack - call this once your own exit animation for it has finished. Fires OnNotificationRemoved. No-ops if Handle doesn't exist. |
| `Clear All Notifications()` |  | Immediately clears every notification, skipping the dismiss phase entirely - fires OnNotificationRemoved for each one (never OnNotificationDismissed, since there's no dismissing period here). Useful for a "clear all" button or a level transition. |
| `Is Notification Valid(Integer Handle)` | Boolean | Whether Handle still refers to a live notification (dismissing or not) - guard against a stale Handle in an animation callback with this before touching it further. *(pure)* |
| `Get Notification Visual Slot Index(Integer Handle)` | Integer | 0 for the newest notification (closest to whichever edge bStackFromTop anchors to), increasing for older ones - lets you compute an entry's own expected on-screen position yourself (from EntrySize/EntrySpacing/bStackFromTop) without needing live geometry, e.g. to set up a slide-in animation's starting point. Returns INDEX_NONE if Handle doesn't exist. *(pure)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Notification Added` | `Handle` (Integer) | Fires right after a new notification is added, with its Handle - the cue to start an entrance animation. |
| `On Notification Dismissed` | `Handle` (Integer) | Fires the moment a notification starts dismissing (manual call, Duration timeout, or MaxVisibleNotifications eviction) - the cue to start an exit animation. The notification is still on screen at this point; it isn't actually gone until OnNotificationRemoved. |
| `On Notification Removed` | `Handle` (Integer) | Fires once a notification is actually removed (explicit RemoveNotification call, the RemovalGracePeriod fallback, or ClearAllNotifications) - final cleanup cue. Fires for every entry ClearAllNotifications removes too, even though OnNotificationDismissed doesn't. |

## See Also

* [Floating Combat Text](../hud/floating-combat-text.md)
