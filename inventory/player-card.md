# Player Card

**A card frame with a free content slot. Swap the frame for rarity tiers.**

![Player Card](../docs-assets/player-card.gif)

A background behind your content, a frame in front of it, and a slot for anything in between: a photo, a [Radar Chart](../charts/radar-chart.md) of stats, a name. The frame never blocks clicks on the content.

**Good for:**

* Sports and trading cards
* Character and roster select
* Rows in a [Leaderboard Ladder](../menus/leaderboard-ladder.md)

## Set It Up

1. Drag **Player Card** from the palette.
2. Set **Background Brush** and **Border Brush** (the frame).
3. Drop one child in, usually an Overlay or Vertical Box with your layout.
4. For rarity, call **Set Border Brush** from your own rarity logic.

## Tips & Gotchas

* A glowing frame is a material on the Border Brush.
* **Content Padding** keeps the content inside the frame.

## Reference

### Properties

| Property | Type | Default | What it does |
| --- | --- | --- | --- |
| `Background Brush` | Slate Brush |  | Drawn behind the content - the card's own backing/fill. Can be a Material like every other visual in this module. |
| `Border Brush` | Slate Brush |  | Drawn on top of the content, framing it - the actual "rarity border" look. Swap this at runtime (via SetBorderBrush) based on your own game's rarity/tier logic; can be a Material for glow/shine effects. |
| `Content Padding` | Margin | `8` | Space between the card's own edges and its content, so content doesn't overlap the frame artwork. |
| `Content Horizontal Alignment` | EHorizontalAlignment | `HAlign_Fill` | How the content is aligned horizontally within the padded area, if it doesn't fill it. |
| `Content Vertical Alignment` | EVerticalAlignment | `VAlign_Fill` | How the content is aligned vertically within the padded area, if it doesn't fill it. |

### Functions

| Function | Returns | What it does |
| --- | --- | --- |
| `Set Background Brush(Slate Brush New Background Brush)` |  | Runtime setter for BackgroundBrush - the main entry point for swapping a card's look based on your own rarity/tier logic at runtime. Necessary because a plain Blueprint "Set" node on a BlueprintReadWrite UPROPERTY only writes the variable in memory - unlike editing the same property in the Designer (which routes through PostEditChangeProperty/SynchronizeProperties), it does nothing to the already-built underlying Slate widget, so the change would silently not appear. |
| `Set Border Brush(Slate Brush New Border Brush)` |  | Runtime setter for BorderBrush - see SetBackgroundBrush for why this exists. This is the one you'll call most: swapping the frame is what actually reads as "this card changed rarity." |
