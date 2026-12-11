# FAQ

## Do I need C++?

No. Everything is set up in the Widget Designer and driven from Blueprint.

## Does it work on mobile?

The widgets are plain engine C++ with no editor or platform-specific code, and radial menus, drag and drop and sliders take touch input. An Android test build is coming right after launch; this answer will be updated with the result.

## Does it work with a gamepad?

Radial Menu takes a stick direction directly. For everything else, [Analog Cursor](../input/analog-cursor.md) gives the controller a real cursor. Button, Toggle Switch and the Settings Rows also take normal UMG focus navigation.

## Can I make it match my art style?

Yes. Every visual is a brush, so a texture, a color or a material. Nothing has a look baked in.

## Why don't the widgets animate?

So they fit any game. Each one fires events when its state changes, and you play your own animation. See [Core Concepts](../getting-started/core-concepts.md).

## Do I need the plugin in my shipped game?

Yes, the runtime module ships with your game since the widgets live there. The editor module (Nine-Slice Editor) doesn't.

## Can I use these inside my own Widget Blueprints?

Yes, that's the normal way. Drop them into any Widget Blueprint like stock widgets.

## Is there demo content?

Not bundled yet. The [Recipes](../recipes/weapon-wheel.md) section walks through full screens.

## Standard vs Professional license?

Same plugin, same features. The tier only changes the seat count.
