# Installation

![Installation](../docs-assets/install-palette.png)

## From Fab

1. Open the **Epic Games Launcher**, go to **Fab Library** and find **UMGToolkit**.
2. Click **Install to Engine** and pick your engine version.
3. Open your project, go to **Edit > Plugins**, search for **UMGToolkit** and tick it.
4. Restart the editor when it asks.

## Check It Worked

Open any Widget Blueprint. In the **Palette** panel there's now a **UMG ToolKit** category with all the widgets in it.

If you don't see it, type "UMGTK" in the palette search box to list every widget in the kit. The same name works in Blueprint pickers and Cast nodes (Cast To UMGTK Radial Menu). In C++ and Python the classes keep their real names, e.g. `UUMGGrouperRadialMenu`.

## What Gets Installed

Two modules:

* **UMGGrouper** (Runtime): all the widgets. This one ships in your packaged game.
* **UMGToolkit** (Editor): the [Nine-Slice Editor](../editor/nine-slice-editor.md). Editor only, it never ends up in a build.

No content, no project settings and no extra plugins. Nothing changes in your project until you place a widget.

## Using It From C++

Blueprint-only projects can skip this. If you want to use the widgets from C++, add the runtime module to your `.Build.cs`:

```csharp
PublicDependencyModuleNames.AddRange(new string[] { "UMG", "UMGGrouper" });
```

Widget class names start with `UUMGGrouper`, for example `UUMGGrouperRadialMenu`.

## Next

[Quick Start](quick-start.md): build a weapon wheel in 5 minutes.
