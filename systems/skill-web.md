# Skill Web

**A skill constellation where a node can need two or more prerequisites.**

![Skill Web](../docs-assets/skill-web.gif)

A Tree Panel node has one parent. A Skill Web node can have several (**Prerequisite IDs**), so you can build "needs A and B" unlocks and nodes you can reach from more than one path. You place nodes by hand, and curved connectors join them. Connectors light up on their own when the node they lead into unlocks.

**Good for:**

* Passive skill constellations
* Crafting recipe webs
* Star maps and research webs

## Set It Up

1. Drag **Skill Web** from the palette.
2. Drop nodes in. Under Slot, set **Node ID** and **Position**.
3. Fill **Prerequisite IDs** with the nodes each one needs. Empty means a starting node.
4. Pick a **Connector Style**: Line, or Ribbon (a textured band that can use a material).
5. Bind **On Node Clicked** and call **Set Node Locked** to unlock.

## Tips & Gotchas

* Loops are cut for you. A prerequisite that would make a loop is logged and skipped, and the rest of the node still works.
* **Curve Strength** sets how much the connectors bend.
* Connectors start and end at the node edges, so they never cross your icons.
* Connectors into a locked node use **Locked Line Color** (Line) or the node Slot **Locked Connector Brush** (Ribbon). An empty locked brush falls back to the unlocked one.
* Same node events and lock options as [Tree Panel](tree-panel.md).
* Build from data with a **Skill Web Data** asset and **Populate From Data**.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Curve Strength` | Float | `40` |  |
| `Curve Resolution` | Integer | `16` |  |
| `Unlocked Line Color` | Linear Color | `White` |  |
| `Locked Line Color` | Linear Color | `0.3, 0.3, 0.3, 1` |  |
| `Line Thickness` | Float | `2` |  |
| `Draw Connectors In Front` | Boolean | `false` |  |
| `Locked Look` | UMGGrouperLockedLook |  | What locked nodes look like when they're locked with the Locked Look treatment: opacity, tint, desaturation and an optional lock icon. Any node can override it. |
| `Default Size Mode` | UMGGrouperSizeMode | `Fixed` | Size mode newly-added children default to. Each slot can override this afterward via SizeMode. *(from Panel Base)* |

### Child Slot Properties

Select a child in the hierarchy to see these in its Details panel, under **Slot**.

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Node ID` | Name |  | Stable, author-assigned identifier for this node, unique within the owning panel. This is what other nodes reference via PrerequisiteIDs - give it a meaningful name (e.g. "Warrior_Str_1") rather than relying on the auto-generated placeholder assigned when the slot was created. |
| `Prerequisite IDs` | Array of Name |  | NodeIDs of every node this one requires - a true graph, not a single ParentID: a node can list 2+ prerequisites (an AND-gate unlock, e.g. requiring both a Strength and an Agility node before this one unlocks). Empty means this node is a root/starting node. A PrerequisiteID that doesn't resolve to any slot, or that would close a cycle, is logged and dropped - see ValidateResolveAndOrder. |
| `Position` | Vector 2D | `ZeroVector` | This node's position, in local panel space (pixels) - manually authored, not computed. Unlike every other UMGGrouper slot's PositionOffset (a manual nudge ON TOP OF a formula-computed position), this IS the position - a constellation is designer-placed, there's no layout algorithm here to nudge away from. |
| `Size` | Vector 2D | `100, 100` |  |
| `Is Locked` | Boolean | `false` | Whether this specific node is locked. Set via SetNodeLocked, which also handles scope (direct successors/entire downstream flow) and cascading - don't set this directly unless you're deliberately bypassing that. *(read only)* |
| `Lock Treatment` | UMGGrouperLockTreatment | `GreyOut` | How this node is visually treated while locked. Only meaningful when bIsLocked is true. *(read only)* |
| `Override Locked Look` | Boolean | `false` | Gives this node its own Locked Look instead of the panel's. |
| `Locked Look Override` | UMGGrouperLockedLook |  | This node's own Locked Look, used when bOverrideLockedLook is on. |
| `Connector Style` | UMGGrouperSkillWebConnectorStyle | `Line` | How every connector leading INTO this node (from each of its, possibly multiple, prerequisites) is rendered - same "the child/destination slot owns its own incoming branch's style" convention BranchStyle already uses, generalized to potentially several incoming connectors sharing this one style. |
| `Override Line Style` | Boolean | `false` | If true, this node's Line-style incoming connectors use UnlockedLineColorOverride/LockedLineColorOverride/LineThicknessOverride instead of the owning panel's own UnlockedLineColor/LockedLineColor/LineThickness. Ignored unless ConnectorStyle is Line. |
| `Unlocked Line Color Override` | Linear Color | `White` | Used instead of the panel's UnlockedLineColor for this node's incoming connectors while THIS node is not locked, when bOverrideLineStyle is true. |
| `Locked Line Color Override` | Linear Color | `0.3, 0.3, 0.3, 1` | Used instead of the panel's LockedLineColor for this node's incoming connectors while THIS node IS locked, when bOverrideLineStyle is true. |
| `Line Thickness Override` | Float | `2` | Used instead of the panel's LineThickness for this node's incoming connectors, when bOverrideLineStyle is true. |
| `Unlocked Connector Brush` | Slate Brush |  | Brush this node's incoming connectors use while THIS node is NOT locked, when ConnectorStyle is Ribbon. Can be a Material. |
| `Locked Connector Brush` | Slate Brush |  | Brush this node's incoming connectors use while THIS node IS locked, when ConnectorStyle is Ribbon - e.g. a cracked/greyed-out texture versus a glowing unlocked one. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Refresh Layout()` |  | Recomputes connector geometry immediately - call after changing NodeID/PrerequisiteIDs/Position on any slot, or CurveStrength/CurveResolution, at runtime via Blueprint/C++. There's no position algorithm to re-run (Position is manually authored), only the drawn connectors depend on current state. |
| `Get Skill Web Slot(Integer Child Index)` | UMGGrouperSkillWebSlot | Convenience slot accessor, since UPanelWidget's Slots array is typed as the base UPanelSlot. |
| `Get Skill Web Slot By Node ID(Name Node ID)` | UMGGrouperSkillWebSlot | Looks up a node by its NodeID - the primary way to find a specific node again after adding it. Returns nullptr if no slot currently claims that NodeID. |
| `Get Node Widget(Name Node ID)` | Widget | One-hop convenience: GetSkillWebSlotByNodeID(NodeID)->GetNodeContent() in a single call. Returns nullptr if NodeID isn't claimed by any slot. *(pure)* |
| `Add Node With Prerequisites(Widget New Widget, Name Node ID, Array of Name Prerequisite IDs, Vector 2D Position)` | Integer | Adds NewWidget as a child of this panel and wires it into the graph in one call, wrapping AddChild + slot casting + NodeID/PrerequisiteIDs/Position assignment + a layout refresh. NodeID must be unique within this panel; an empty PrerequisiteIDs array makes this node a root/starting node. Returns the new node's array index, or INDEX_NONE if NewWidget was null. |
| `Populate From Data(UMGGrouperSkillWebData Skill Web Data)` |  | Clears all existing children and rebuilds the graph from SkillWebData: for each record, spawns WidgetClass via NewObject and wires it in via AddNodeWithPrerequisites, then applies each record's lock state. |
| `Set Node Locked(Name Node ID, Boolean Locked, UMGGrouperLockScope Scope, UMGGrouperLockTreatment Treatment)` |  | Locks or unlocks the node identified by NodeID according to Scope (this node only / its direct successors - nodes that list it as a prerequisite / the entire downstream flow) and Treatment (grey out vs hide). Hide always cascades to every downstream node that depends (directly or transitively) on a hidden node, regardless of Scope. Does nothing if NodeID isn't currently claimed by any slot. |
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

#### UMGGrouperLockedLook

How a locked node looks when its treatment is Locked Look. Set once on the panel, override per node.

| Field | Type | Default | What it does |
| --- | --- | --- | --- |
| `Opacity` | Float | `0.4` | Opacity of the whole node while locked. 1 keeps it solid so connectors don't show through. |
| `Tint` | Linear Color | `White` | Color multiplied over the node while locked. Dark grey reads as "locked" without making it see-through. |
| `Desaturate` | Boolean | `true` | Draws the node with Unreal's disabled style: images get desaturated and buttons switch to their Disabled brush. |
| `Lock Icon` | Slate Brush |  | Image drawn on top of the locked node, e.g. a padlock. Leave the image empty for no icon. Its Image Size is the icon size. |
| `Icon Horizontal Alignment` | EHorizontalAlignment | `HAlign_Center` |  |
| `Icon Vertical Alignment` | EVerticalAlignment | `VAlign_Center` |  |
| `Icon Padding` | Margin | `0` | Space between the node's edges and the icon, for nudging it into a corner. |

#### UMGGrouperLockScope

| Value | What it means |
| --- | --- |
| `ThisNodeOnly` |  |
| `DirectChildren` |  |
| `EntireFlow` |  |

#### UMGGrouperLockTreatment

| Value | What it means |
| --- | --- |
| `Locked Look` | Draws the node with the panel's Locked Look (opacity, tint, desaturation, lock icon - all up to you). |
| `Hide` | Removes the node and everything locked under it from layout and rendering. |
| `No Visual Change` | Leaves the node exactly as it is, for when your own node widget shows its locked state itself. |

#### UMGGrouperSkillWebConnectorStyle

How the connector(s) leading INTO a node (from each of its prerequisites) are rendered - see ConnectorStyle.

| Value | What it means |
| --- | --- |
| `None` | No visual connector - just positioned nodes. |
| `Line` | A drawn curve between prerequisite and node centers, no asset required - color/thickness only, no texture. |
| `Ribbon` | A tessellated ribbon following the exact same bezier curve as Line, textured with a dev-supplied brush (can be a Material) - the curve's shape never changes, only how it's drawn does. |

## See Also

* [Tree Panel](../systems/tree-panel.md)
