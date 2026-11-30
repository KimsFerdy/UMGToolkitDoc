# Enemy Nameplates

![Enemy Nameplates](../docs-assets/recipe-nameplates.gif)

A nameplate with a health bar over every enemy, sliding along the screen edge when they're off screen and fading out far away.

## Build the Plate

1. Make `WBP_Nameplate`: a Canvas Panel root stretched full screen, with a **World Follower** filling it.
2. Inside the follower, a Vertical Box with the name and a [Layered Resource Bar](../progress/layered-resource-bar.md) (health + shield).
3. Set **Edge Behavior** to Clamp, **World Space Offset** to `0, 0, 120`.

## One Per Enemy

In the enemy's Begin Play: Create Widget, Add to Viewport, set the follower's **World Target Actor** to self. Keep the widget in a variable and remove it when the enemy dies.

When the enemy takes damage, call **Set Layer Value** on the bar.

## Fade With Distance

Set **Distance Threshold** to `3000`. Bind **On Distance Threshold Reached** and play a fade animation in or out.

## Lots of Enemies?

For dozens on screen, one Widget Component per enemy can be cheaper. World Follower is great for bosses, objectives and a handful of targets.
