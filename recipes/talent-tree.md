# Talent Tree

![Talent Tree](../docs-assets/recipe-talent-tree.gif)

A talent tree with points to spend: locked nodes are greyed out, clicking an available node spends a point and opens up its children.

## Build the Tree

1. Add a **Tree Panel** with Branch Style Line.
2. Add a node widget for each talent (an Image with a frame works). Set **Node ID** and **Parent ID** on each.
3. On Construct, call **Set Node Locked** on every root's children with Scope **Entire Flow**, Treatment **Locked Look**, so only the roots are open.

## Spending Points

Bind **On Node Clicked**:

1. If you have no points, or this node is already learned, stop.
2. Add the Node ID to a "Learned" set and subtract a point.
3. Call **Set Node Locked** (Node ID, false, Scope **Direct Children**, Locked Look) so its children open up.
4. Use **Get Node Widget** to swap the node to a "learned" look.

## Save and Load

Save the Learned set. On load, run step 3 for each saved Node ID in tree order.

## Need Two Prerequisites?

If a talent needs two others, use [Skill Web](../systems/skill-web.md) instead. Same events and lock calls.
