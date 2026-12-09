PAGES = [
dict(slug='systems/tree-panel', title='Tree Panel', cls=['UUMGGrouperTreePanel'], slot='UUMGGrouperTreeSlot',
     tagline='Talent and tech trees with lock states, branch lines and drag-to-reparent.',
     gifs=[('tree-panel.gif', 'Talent tree: clicking a node unlocks it and its children light up, then dragging one node onto another to reparent it'),
           ('tree-panel-ids.png', 'Details panel of a Tree Panel child showing Node ID, Parent ID, Sibling Order and Branch Style')],
     intro='Every node has a **Node ID** and points at its parent by **Parent ID**, so links are by name, not by order. Reorder the Hierarchy and the tree stays the same. The panel lays everything out with no overlap, however lopsided the tree is.',
     good=['Talent and skill trees', 'Tech trees', 'Quest and dialogue trees', 'Battle-pass tracks (with [Reward Ladder](reward-ladder.md))'],
     setup=['Drag **Tree Panel** from the palette.', 'Drop a widget in for the root. Under Slot, give it a **Node ID** like `Root`.', 'Drop more widgets in. Set each one\'s **Node ID** and set **Parent ID** to its parent\'s Node ID.', 'Use **Sibling Order** to order children left to right (10, 20, 30 leaves room to insert later).', 'Pick a **Branch Style**: Line (no art needed) or Image.'],
     sections=[
('Clicking and Dragging Nodes', '''Any widget works as a node, even a plain Image. The panel wraps each one so it gets clicks, hover and drag:

* **On Node Clicked** gives you the Node ID and which mouse button.
* **On Node Hovered** / **On Node Unhovered** for tooltips.
* **On Node Dropped** gives the target and the dragged node. To reparent, call **Add Node With Parent** on the dragged node's widget with the new parent.'''),
('Locking', '''**Set Node Locked** takes a **Scope** and a **Treatment**:

* Scope: This Node Only, Direct Children, or Entire Flow (everything below it).
* Treatment: **Locked Look** (keeps its place, drawn with the panel's Locked Look), **Hide** (collapsed, and its whole branch hides too), or **No Visual Change** (your node widget shows the locked state itself).

**Locked Look** (on the panel, under Locked Look) is yours to style:

* **Opacity**: 1 keeps locked nodes solid, lower makes them see-through.
* **Tint**: a color multiplied over the node. Dark grey reads as locked without fading it.
* **Desaturate**: draws it in Unreal's disabled style (images go grey, buttons use their Disabled brush).
* **Lock Icon**: any image drawn on top, like a padlock, with alignment and padding to tuck it into a corner. Leave it empty for no icon.

Want one node to look different? Tick **Locked Look Override** on that node's Slot.

Lines follow the lock too. The branch into a locked node uses **Locked Line Color** (or the Slot's **Locked Branch Image Brush** for Image branches). Nodes locked with No Visual Change keep their normal line.'''),
('Building From Data', 'Make a **Tree Data** asset (Content Browser > Miscellaneous > Data Asset) with one record per node, then call **Populate From Data**. Good for trees with a lot of nodes or ones loaded at runtime.'),
     ],
     tips=['**Get Node Widget** gets you the actual widget for a Node ID.', 'New nodes get a placeholder Node ID. Rename it right away.', 'Node IDs are case sensitive.', 'Large trees: wrap the panel in a Scroll Box. There\'s no built-in zoom yet.'],
     see=['systems/reward-ladder', 'systems/skill-web', 'recipes/talent-tree']),

dict(slug='systems/reward-ladder', title='Reward Ladder', cls=['UUMGGrouperRewardLadder', 'UUMGGrouperRewardLadderData'], index=False,
     tagline='Unlocks Tree Panel nodes from one progress number, for battle passes and streaks.',
     gifs=[('reward-ladder.gif', 'Straight 5-tier login-streak track, progress going 1 > 5 and each tier unlocking in turn')],
     intro='Reward Ladder isn\'t a widget. It\'s a small runtime object that reads a ladder design (a data asset) and locks or unlocks [Tree Panel](tree-panel.md) nodes as progress goes up. Your whole update path is one call: **Set Progress**.',
     sections=[
('The Three Pieces', '''| Piece | What it is | How many |
| --- | --- | --- |
| **Tree Panel** | The rewards on screen. | One per screen. |
| **Reward Ladder Data** | A data asset: each rung's threshold and which Node ID it unlocks. | One per ladder design, shared by everyone. |
| **Reward Ladder** | The runtime object holding one player's progress. | **One per player.** Never share it. |'''),
('Example: 5-Day Login Streak', '''1. Build a Tree Panel with 5 nodes, no parents, Sibling Order 0, 10, 20, 30, 40. Node IDs `Reward_Day1` to `Reward_Day5`.
2. Make a **Reward Ladder Data** asset. Add 5 **Rungs**: Threshold 1 to 5, Node ID `Reward_Day1` to `Reward_Day5`, Permanent Unlock on.
3. Once per player, call **Create From Data** and store the result in a variable on your Player Controller or save game.
4. Whenever the streak changes, call **Set Progress** (Tree Panel, streak count). That's it.
5. To take a reward back (a refund, a cheat fix), call **Revoke Rung** with the rung's index in the data asset.'''),
('Permanent or Live', '''* **Permanent Unlock on** (default): once reached, the rung stays unlocked even if progress drops. What a battle pass wants.
* **Permanent Unlock off**: unlocked only while progress is at or above the threshold. Good for a "current rank" display.'''),
     ],
     tips=['Call **Create From Data** once. Calling it again resets everything.', 'A rung doing nothing? Check the Node ID spelling. A mismatch logs a warning in the Output Log.', '**Revoke Rung** takes the rung\'s index, not a Node ID.'],
     see=['systems/tree-panel']),

dict(slug='systems/skill-web', title='Skill Web', cls=['UUMGGrouperSkillWeb'], slot='UUMGGrouperSkillWebSlot',
     tagline='A skill constellation where a node can need two or more prerequisites.',
     gifs=[('skill-web.gif', 'Constellation with curved connectors: unlocking two nodes lights both connectors into a third node that needs both, Ribbon connectors with a glowing material')],
     intro='A Tree Panel node has one parent. A Skill Web node can have several (**Prerequisite IDs**), so you can build "needs A and B" unlocks and nodes you can reach from more than one path. You place nodes by hand, and curved connectors join them. Connectors light up on their own when the node they lead into unlocks.',
     good=['Passive skill constellations', 'Crafting recipe webs', 'Star maps and research webs'],
     setup=['Drag **Skill Web** from the palette.', 'Drop nodes in. Under Slot, set **Node ID** and **Position**.', 'Fill **Prerequisite IDs** with the nodes each one needs. Empty means a starting node.', 'Pick a **Connector Style**: Line, or Ribbon (a textured band that can use a material).', 'Bind **On Node Clicked** and call **Set Node Locked** to unlock.'],
     tips=['Loops are cut for you. A prerequisite that would make a loop is logged and skipped, and the rest of the node still works.', '**Curve Strength** sets how much the connectors bend.', 'Connectors start and end at the node edges, so they never cross your icons.', 'Connectors into a locked node use **Locked Line Color** (Line) or the node Slot **Locked Connector Brush** (Ribbon). An empty locked brush falls back to the unlocked one.', 'Same node events and lock options as [Tree Panel](tree-panel.md).', 'Build from data with a **Skill Web Data** asset and **Populate From Data**.'],
     see=['systems/tree-panel']),
]

PAGES += [
dict(slug='inventory/inventory-grid', title='Drag-Drop Inventory Grid', cls=['UUMGGrouperInventoryGrid'],
     tagline='An inventory grid with drag and drop, stack merging, sorting, filtering and rarity borders.',
     gifs=[('inventory-grid.gif', 'Dragging an item onto an empty slot (move), onto the same item (stacks merge), onto another item (swap), then filtering by category and sorting by rarity')],
     intro='One widget draws the whole grid. Drag an item onto an empty slot and it moves. Onto the same item and the stacks merge, leftovers stay behind. Onto something else and they swap. You get the result in **On Item Dropped**.',
     good=['RPG and survival inventories', 'Stash and bank screens', 'Loot screens'],
     setup=['Drag **Drag-Drop Inventory Grid** from the palette.', 'Set **Columns**, slot size and the slot brushes.', 'Fill **Rarity Tier Colors** (index 0 = common, 1 = rare...).', 'At runtime call **Add Item** when the player picks something up.'],
     tips=['**Add Item** tops up existing stacks first, then fills empty slots. It returns -1 if nothing fit.', '**Set Category Filter** dims items that don\'t match instead of hiding them, so nothing jumps around.', '**Move Or Merge Or Swap** is callable directly, for an auto-sort button for example.', '**On Slot Clicked** tells you left from right click, for a context menu.'],
     see=['inventory/equipment-slots-ring', 'recipes/inventory-screen']),

dict(slug='inventory/equipment-slots-ring', title='Equipment Slots Ring', cls=['UUMGGrouperEquipmentSlotsRing'],
     tagline='A paper-doll screen: a body silhouette with gear slots around it.',
     gifs=[('equipment-slots-ring.gif', 'Body silhouette with head/chest/weapon/boots/ring slots, equipping items, then dragging one ring slot onto the other ring slot')],
     intro='Each slot sits at its own distance and angle from the body, like [Radar Panel](../layout/radar-panel.md). Slots with the same **Slot Type** can swap by drag, so two ring slots swap but a helmet can\'t go in the weapon slot.',
     good=['Character equipment screens', 'Vehicle or mech loadouts', 'Gear pairing with the [Inventory Grid](inventory-grid.md)'],
     setup=['Drag **Equipment Slots Ring** from the palette.', 'Set **Body Silhouette Brush** and its size.', 'Add **Slots**: Slot Type (like `Head`), Distance, Angle and an empty icon.', 'At runtime call **Equip Item** and **Unequip Item**.'],
     tips=['Moving items from the inventory into the ring is up to your game logic. Call **Equip Item** from your own drop handling.', '**Find Slot Index By Type** gets the slot index for a type like "Head".', 'Rarity borders work the same as the Inventory Grid.'],
     see=['inventory/inventory-grid']),

dict(slug='inventory/shop-carousel', title='Shop Carousel', cls=['UUMGGrouperShopCarousel'],
     tagline='An item shop that shows as a grid or a carousel, from the same item list.',
     gifs=[('shop-carousel.gif', 'Shop in Carousel mode scrolling with Next/Previous (focused item larger, sides faded), then Layout Style switched to Grid with a category filter')],
     intro='Grid mode shows the whole catalog. Carousel mode shows one big focused item with smaller ones fading out to the sides. Both use the same **Items** list, with price tags, a currency icon and a "hot" badge.',
     good=['In-game stores', 'Card-pack and cosmetics shops', 'Level or mode pickers'],
     setup=['Drag **Shop Carousel** from the palette.', 'Add **Items**: icon, price, name, rarity, Is Hot.', 'Set **Currency Icon Brush** and **Hot Badge Brush**.', 'Pick **Layout Style**. In Carousel mode, wire buttons to **Next Item** / **Previous Item**.', 'Bind **On Item Clicked** for buying.'],
     tips=['The widget doesn\'t take money. **On Item Clicked** is your buy or select hook.', '**Max Visible Side Items** caps how many show on each side of the carousel.']),

dict(slug='inventory/tactical-formation-selector', title='Tactical Formation Selector', cls=['UUMGGrouperTacticalFormationSelector'],
     tagline='A pitch or map with player tokens you drag anywhere, plus one-call preset formations.',
     gifs=[('tactical-formation.gif', 'Pitch with 11 tokens, dragging two freely, then Apply Formation Preset snapping all of them into a new shape')],
     intro='Tokens aren\'t stuck to slots. Drag one anywhere on the pitch. **Apply Formation Preset** moves every token at once, so a formation button is one call. You supply the presets, the widget doesn\'t ship any.',
     good=['Sports management formations', 'Squad placement before a battle', 'Tabletop and board setups'],
     setup=['Drag **Tactical Formation Selector** from the palette.', 'Set **Pitch Background Brush** and **Pitch Size**.', 'Add **Tokens**: icon, team color, label, position (0 to 1 on both axes).', 'For presets, keep arrays of positions and call **Apply Formation Preset**.'],
     tips=['**On Token Moved** fires once per finished drag, not every frame.', 'Untick **Allow Dragging** for a view-only display.', '**Snap To Grid** keeps it tidy.']),

dict(slug='inventory/player-card', title='Player Card', cls=['UUMGGrouperPlayerCard'],
     tagline='A card frame with a free content slot. Swap the frame for rarity tiers.',
     gifs=[('player-card.gif', 'Player card with photo and a radar chart inside, frame brush swapped bronze > silver > gold > special')],
     intro='A background behind your content, a frame in front of it, and a slot for anything in between: a photo, a [Radar Chart](../charts/radar-chart.md) of stats, a name. The frame never blocks clicks on the content.',
     good=['Sports and trading cards', 'Character and roster select', 'Rows in a [Leaderboard Ladder](../menus/leaderboard-ladder.md)'],
     setup=['Drag **Player Card** from the palette.', 'Set **Background Brush** and **Border Brush** (the frame).', 'Drop one child in, usually an Overlay or Vertical Box with your layout.', 'For rarity, call **Set Border Brush** from your own rarity logic.'],
     tips=['A glowing frame is a material on the Border Brush.', '**Content Padding** keeps the content inside the frame.']),
]
