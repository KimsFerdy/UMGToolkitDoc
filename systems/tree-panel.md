# Tree Panel

**Talent and tech trees with lock states, branch lines and drag-to-reparent.**

![Tree Panel](../docs-assets/tree-panel.gif)

Every node has a **Node ID** and points at its parent by **Parent ID**, so links are by name, not by order. Reorder the Hierarchy and the tree stays the same. The panel lays everything out with no overlap, however lopsided the tree is.

**Good for:**

* Talent and skill trees
* Tech trees
* Quest and dialogue trees
* Battle-pass tracks (with [Reward Ladder](reward-ladder.md))

## Set It Up

1. Drag **Tree Panel** from the palette.
2. Drop a widget in for the root. Under Slot, give it a **Node ID** like `Root`.
3. Drop more widgets in. Set each one's **Node ID** and set **Parent ID** to its parent's Node ID.
4. Use **Sibling Order** to order children left to right (10, 20, 30 leaves room to insert later).
5. Pick a **Branch Style**: Line (no art needed) or Image.

![Details panel of a Tree Panel child showing Node ID, Parent ID, Sibling Order and Branch Style](../docs-assets/tree-panel-ids.png)

## Clicking and Dragging Nodes

Any widget works as a node, even a plain Image. The panel wraps each one so it gets clicks, hover and drag:

* **On Node Clicked** gives you the Node ID and which mouse button.
* **On Node Hovered** / **On Node Unhovered** for tooltips.
* **On Node Dropped** gives the target and the dragged node. To reparent, call **Add Node With Parent** on the dragged node's widget with the new parent.

## Locking

**Set Node Locked** takes a **Scope** and a **Treatment**:

* Scope: This Node Only, Direct Children, or Entire Flow (everything below it).
* Treatment: Grey Out (dimmed and disabled, keeps its place) or Hide (collapsed, and its whole branch hides too).

## Building From Data

Make a **Tree Data** asset (Content Browser > Miscellaneous > Data Asset) with one record per node, then call **Populate From Data**. Good for trees with a lot of nodes or ones loaded at runtime.

## Tips & Gotchas

* **Get Node Widget** gets you the actual widget for a Node ID.
* New nodes get a placeholder Node ID. Rename it right away.
* Node IDs are case sensitive.
* Large trees: wrap the panel in a Scroll Box. There's no built-in zoom yet.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Horizontal Spacing` | Float | `40` |  |
| `Vertical Spacing` | Float | `100` |  |
| `Default Branch Style` | UMGGrouperTreeBranchStyle | `Line` |  |
| `Line Thickness` | Float | `2` |  |
| `Line Color` | Linear Color | `White` |  |
| `Draw Branches In Front` | Boolean | `false` |  |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Node ID` | Name |  |  |
| `Parent ID` | Name |  |  |
| `Sibling Order` | Integer | `0` |  |
| `Branch Style` | UMGGrouperTreeBranchStyle | `Line` |  |
| `Branch Image Brush` | Slate Brush |  |  |
| `Override Line Color` | Boolean | `false` |  |
| `Line Color Override` | Linear Color | `White` |  |
| `Line Thickness Override` | Float | `2` |  |
| `Position Offset` | Vector 2D | `ZeroVector` |  |
| `Size` | Vector 2D | `100, 100` |  |
| `Is Locked` | Boolean | `false` |  *(read only)* |
| `Lock Treatment` | UMGGrouperLockTreatment | `GreyOut` |  *(read only)* |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Refresh Layout()` |  | Recomputes the tree layout immediately - call after changing NodeID/ParentID/SiblingOrder on any slot, or HorizontalSpacing/VerticalSpacing, at runtime via Blueprint/C++. |
| `Get Tree Slot(Integer Child Index)` | UMGGrouperTreeSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. @param ChildIndex Index into the Slots array. |
| `Get Tree Slot By Node ID(Name Node ID)` | UMGGrouperTreeSlot | Looks up a node by its NodeID - the primary way to find a specific node again after adding it, since NodeID (unlike array index) doesn't shift when the tree is reordered. Returns nullptr if no slot currently claims that NodeID. @param NodeID The node identifier to look up. |
| `Get Node Widget(Name Node ID)` | Widget | One-hop convenience: GetTreeSlotByNodeID(NodeID)->GetNodeContent() in a single call. Returns nullptr if NodeID isn't claimed by any slot. @param NodeID The node identifier to look up. *(pure)* |
| `Add Node With Parent(Widget New Widget, Name Node ID, Name Parent ID, Integer Sibling Order = -1)` | Integer | Adds NewWidget as a child of this panel and wires it into the tree under ParentID in one call, wrapping AddChild + slot casting + NodeID/ParentID assignment + a layout refresh. @param NewWidget The widget to add as a new node's content. @param NodeID Must be unique within this panel. @param ParentID NAME_None makes this node a root. @param SiblingOrder Controls left-to-right order among children sharing the same ParentID - pass -1 (the default) to auto-append after the current last sibling. @return The new node's array index, or INDEX_NONE if NewWidget was null. |
| `Populate From Data(class UMGGrouperTreeData Tree Data)` |  | Clears all existing children and rebuilds the tree from TreeData: for each record, spawns WidgetClass via NewObject and wires it in via AddNodeWithParent, then applies each record's lock state. @param TreeData The data asset describing the tree to populate from. |
| `Set Node Locked(Name Node ID, Boolean Locked, UMGGrouperLockScope Scope, UMGGrouperLockTreatment Treatment)` |  | Locks or unlocks the node identified by NodeID. @param NodeID The node to lock/unlock. Does nothing if not currently claimed by any slot. @param bLocked Whether to lock or unlock. @param Scope This node only / its direct children / the entire downstream flow. @param Treatment Grey out vs hide. |
| `Get Grouper Slot(Integer Child Index)` | UMGGrouperSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. *(from Panel Base)* |

### Events

| Event | Params | Fires when |
| --- | --- | --- |
| `On Node Clicked` | `Node ID` (Name), `Button` (Key) |  |
| `On Node Hovered` | `Node ID` (Name) |  |
| `On Node Unhovered` | `Node ID` (Name) |  |
| `On Node Drag Detected` | `Node ID` (Name) |  |
| `On Node Drag Enter` | `Node ID` (Name), `Dragged Node ID` (Name) |  |
| `On Node Drag Leave` | `Node ID` (Name), `Dragged Node ID` (Name) |  |
| `On Node Dropped` | `Node ID` (Name), `Dragged Node ID` (Name) |  |

### Data Types

#### UMGGrouperTreeBranchStyle

| Value | What it means |
| --- | --- |
| `None` |  |
| `Line` |  |
| `Image` |  |

#### UMGGrouperLockScope

| Value | What it means |
| --- | --- |
| `ThisNodeOnly` |  |
| `DirectChildren` |  |
| `EntireFlow` |  |

#### UMGGrouperLockTreatment

| Value | What it means |
| --- | --- |
| `GreyOut` |  |
| `Hide` |  |

## See Also

* [Reward Ladder](../systems/reward-ladder.md)
* [Skill Web](../systems/skill-web.md)
* [Talent Tree](../recipes/talent-tree.md)
