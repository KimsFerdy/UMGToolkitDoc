# Conventions Cheat Sheet

## Runtime Changes

| You want to... | Do this |
| --- | --- |
| Change a value on a bar or gauge | Call its **Set...** function |
| Change a panel's shape (Radius, Columns) | Set it, then **Refresh Layout** |
| Add or remove array entries (rings, entries, slots) | Use **Add...** / **Remove...** / **Set...**, never a raw array node |
| Follow a world target | Plain Set works, it's read every frame |

## Angles

| Value | Points |
| --- | --- |
| `0` | Right |
| `90` | Down |
| `180` | Left |
| `-90` / `270` | Up |

Sweep `360` = full circle. Gauges start at `-90` (12 o'clock).

## Events vs Animation

Widgets snap. Look for **On ... Added / Dismissed / Removed**, **On ... Expanded / Collapsed**, **On ... Hovered / Unhovered** and play your own animation there.

## Indexes and Handles

Arrays use indexes, which shift when you remove something. Notification Feed and Floating Combat Text use handles, which never change. Check them with **Is ... Valid**.

## Palette

Everything is under **UMG ToolKit** in the Widget Designer palette. Class names in C++ start with `UUMGGrouper`.
