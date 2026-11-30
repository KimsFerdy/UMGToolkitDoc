# Inventory Screen

![Inventory Screen](../docs-assets/recipe-inventory.gif)

An inventory with a paper doll: pick items up into the grid, drag them around, right-click to equip.

## Layout

A Horizontal Box with a **Drag-Drop Inventory Grid** on the left (Columns 6) and an **Equipment Slots Ring** on the right with Head, Chest, Weapon, Boots and two Ring slots (both rings with Slot Type `Ring`).

## Picking Up

When the player picks something up, call **Add Item** on the grid with its ID, icon, count, max stack, rarity and category. If it returns -1, the bag is full.

## Equipping

Bind the grid's **On Slot Clicked**. On a right click:

1. Read the slot data and look up the item's slot type (Head, Weapon...) in your own data table.
2. **Find Slot Index By Type** on the ring.
3. **Equip Item** on the ring, then **Clear Slot** on the grid.

Unequipping is the reverse from the ring's **On Slot Clicked**: **Add Item** back into the grid, then **Unequip Item**.

## Filters and Sorting

Add buttons that call **Set Category Filter** ("Weapon", "Armor", or empty for all) and **Sort By Rarity Tier**.
