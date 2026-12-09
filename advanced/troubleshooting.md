# Troubleshooting

## I changed a value and nothing happened

You used a plain Set node at runtime. Use the widget's **Set...** function, or **Refresh Layout** for panels. See [Core Concepts](../getting-started/core-concepts.md).

## My widget is invisible

* Check the brushes. A brush with no texture and Draw As **None** draws nothing.
* Check the size. Many widgets have their own size property (Bar Size, Slot Size, Radius), and a 0 there draws nothing.
* Progress bars at Percent 0 only show the track. Is the track brush set?

## Presenter / World Follower is in the wrong place

Stretch it over the full screen. In a small slot it can only draw inside that slot. Also check that a Player Controller exists (it projects through the owning player).

## Radial Menu: stick picks the opposite wedge

Check **Input Y Points Up** on the menu. Leave it on and pass the raw stick value; if your Blueprint already flips Y, remove that flip. Tick **Show Wedge Debug** and compare the blue line with your thumb.

## A Reward Ladder rung never unlocks

The Node ID in the data asset doesn't match the Tree Panel's. Check the Output Log for "is not claimed by any slot".

## Events fire twice

You bound the event in both the Designer and Event Construct, or bound it in Construct of a widget that gets constructed again. Bind once.

## Combat text or nameplates jitter

Make sure the widget isn't inside a box that resizes. Put it in a full-screen Canvas slot.

## Still stuck?

Open an issue on [GitHub](https://github.com/KimsFerdy/UMGToolkitDoc/issues) with your engine version and a screenshot of the widget's Details panel.
