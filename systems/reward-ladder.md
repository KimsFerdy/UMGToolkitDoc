# Reward Ladder

**Unlocks Tree Panel nodes from one progress number, for battle passes and streaks.**

![Reward Ladder](../docs-assets/reward-ladder.gif)

Reward Ladder isn't a widget. It's a small runtime object that reads a ladder design (a data asset) and locks or unlocks [Tree Panel](tree-panel.md) nodes as progress goes up. Your whole update path is one call: **Set Progress**.

## The Three Pieces

| Piece | What it is | How many |
| --- | --- | --- |
| **Tree Panel** | The rewards on screen. | One per screen. |
| **Reward Ladder Data** | A data asset: each rung's threshold and which Node ID it unlocks. | One per ladder design, shared by everyone. |
| **Reward Ladder** | The runtime object holding one player's progress. | **One per player.** Never share it. |

## Example: 5-Day Login Streak

1. Build a Tree Panel with 5 nodes, no parents, Sibling Order 0, 10, 20, 30, 40. Node IDs `Reward_Day1` to `Reward_Day5`.
2. Make a **Reward Ladder Data** asset. Add 5 **Rungs**: Threshold 1 to 5, Node ID `Reward_Day1` to `Reward_Day5`, Permanent Unlock on.
3. Once per player, call **Create From Data** and store the result in a variable on your Player Controller or save game.
4. Whenever the streak changes, call **Set Progress** (Tree Panel, streak count). That's it.
5. To take a reward back (a refund, a cheat fix), call **Revoke Rung** with the rung's index in the data asset.

## Permanent or Live

* **Permanent Unlock on** (default): once reached, the rung stays unlocked even if progress drops. What a battle pass wants.
* **Permanent Unlock off**: unlocked only while progress is at or above the threshold. Good for a "current rank" display.

## Tips & Gotchas

* Call **Create From Data** once. Calling it again resets everything.
* A rung doing nothing? Check the Node ID spelling. A mismatch logs a warning in the Output Log.
* **Revoke Rung** takes the rung's index, not a Node ID.

## Reference

### Reward Ladder

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Data` | UMGGrouperRewardLadderData |  | The authored configuration this instance was built from. Set by CreateFromData; not meant to be reassigned afterward. *(read only)* |
| `Rung States` | Array of UMGGrouperRewardLadderRungState |  | Runtime state per rung, index-paired with Data->Rungs. *(read only)* |
| `Current Progress` | Float | `0` |  *(read only)* |

#### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Create From Data(UObject World Context Object, UMGGrouperRewardLadderData Ladder Data)` | UMGGrouperRewardLadder | Creates a new runtime Reward Ladder from LadderData, with RungStates initialized fresh (everything locked, nothing ever-unlocked). This is the intended construction path - prefer this over a raw NewObject/Construct Object call, since it also validates LadderData and sizes RungStates to match it correctly. *(static)* |
| `Set Progress(UMGGrouperTreePanel Target Panel, Float New Progress)` |  | Updates CurrentProgress and locks/unlocks each rung's node on TargetPanel accordingly: a rung unlocks once CurrentProgress >= its Data-configured Threshold. Honors each rung's bPermanentUnlock - see Reward Ladder Data. Call this whenever the underlying progress value changes (e.g. on XP gain, level up, win count incrementing). |
| `Revoke Rung(UMGGrouperTreePanel Target Panel, Integer Rung Index)` | Boolean | Forces RungIndex back to locked on TargetPanel, regardless of bPermanentUnlock or whether its threshold is currently met - the explicit "take back a benefit" action (e.g. the player lost access to something they'd earned). Resets bHasEverUnlocked, so a later SetProgress call that re-crosses the threshold unlocks it again normally. Returns false if RungIndex is out of range or TargetPanel is null. |

### Reward Ladder Data

#### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Rungs` | Array of UMGGrouperRewardLadderRungConfig |  |  |
| `Locked Treatment` | UMGGrouperLockTreatment | `GreyOut` | Visual treatment applied to locked rungs. GreyOut (not Hide) is the sane default for a ladder - you usually want to see what's coming, unlike a tech-tree where Hide can be deliberate. |

### Data Types

#### UMGGrouperRewardLadderRungState

Runtime state for one rung, paired index-for-index with its Reward Ladder Data counterpart (Rungs[i] here corresponds to Data->Rungs[i]). Holds only what's actually mutable per-player; Threshold/NodeID/bPermanentUnlock live on the data asset, not duplicated here.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Has Ever Unlocked` | Boolean | `false` | Tracks whether this rung has ever been crossed, independent of current progress - needed to honor the config's bPermanentUnlock once progress later drops. Only SetProgress and RevokeRung should change this; treat it as read-only otherwise. |
| `Threshold Was Met Last Update` | Boolean | `false` | Whether CurrentProgress met this rung's Threshold as of the last SetProgress call - edge- detection state, not a reward-facing concept. Without this, a permanent-unlock rung would re-latch bHasEverUnlocked on every SetProgress call where progress is merely still at/above Threshold, silently undoing RevokeRung the moment anything re-syncs progress (e.g. reopening the rewards screen) without progress ever actually changing. With it, SetProgress only re-latches on a genuine below-to-at/above transition, so a revoke sticks until progress actually dips below Threshold and crosses back up again. |

#### UMGGrouperRewardLadderRungConfig

Static, authored configuration for one rung on a reward ladder: the progress value at which it unlocks, which tree node it corresponds to, and whether the unlock is permanent. Contains no runtime/mutable state (no "has this been unlocked yet" tracking) - that lives on the runtime Reward Ladder instance instead, since a shared data asset must not hold per-player progress.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Threshold` | Float | `0` | The progress value at which this rung unlocks. |
| `Node ID` | Name |  | NodeID (NodeID) of the tree node this rung corresponds to, on whichever panel it's applied to. |
| `Permanent Unlock` | Boolean | `true` | If true, once this rung's threshold is crossed it stays unlocked even if progress later drops back below Threshold (e.g. a battle-pass reward that doesn't un-grant itself if the player later spends currency). If false, the runtime ladder keeps this rung's lock state live, always exactly matching whether current progress meets Threshold. |

#### UMGGrouperLockTreatment

| Value | What it means |
| --- | --- |
| `Locked Look` | Draws the node with the panel's Locked Look (opacity, tint, desaturation, lock icon - all up to you). |
| `Hide` | Removes the node and everything locked under it from layout and rendering. |
| `No Visual Change` | Leaves the node exactly as it is, for when your own node widget shows its locked state itself. |

## See Also

* [Tree Panel](../systems/tree-panel.md)
