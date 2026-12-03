# How a town is stored

A subject's town is the folder `game/content/<subject>/town/`. It is split so
that each kind of change touches one small file, and above all so that one
person or thread can design one building, its art and the art of every one
of its upgrades, by working in that building's folder alone, without opening
anything else. Every building and every upgrade of every building is meant to
have its own art. Art is real SVG files, never text inside JSON.

```
game/content/<subject>/town/
  layout.json              where things stand: hall, wonder, each plot (by node id), growth
  monuments.json           each monument: id, place, the id of its one puzzle
  buildings/<node id>/     one folder per building, named by its DAG node
    building.json          the building's own upgrades in level order (id, icon, name)
    building.svg           the building
    <upgrade id>.svg       the art each upgrade adds, one file per upgrade
  scenery/                 the parts that are not buildings, each optional
    ground.svg foundation.svg site.svg site-laid.svg hall.svg wonder.svg wonder-open.svg monument.svg
  monuments/<id>.svg       a monument's own art, optional
```

**Why these files.**

- **One folder per building, self-contained.** Designing a building means
  choosing its upgrades, drawing it and drawing what each upgrade adds to
  it. Those files belong together and to nothing else, so they sit together, named by the building's DAG node, which
  is the tether to the DAG. Adding or redrawing a building is a change inside
  one folder, and two threads drawing two buildings never touch the same file.
- **Upgrade art is drawn in the building's own frame.** An upgrade's SVG uses
  the same coordinates as `building.svg` (origin at the plot's anchor), so the
  artist places the fountain or the tower exactly where it belongs on that
  building. It is drawn over the building, in the order bought. An upgrade
  with no file yet shows its icon at the next of the building's `spots`
  (from `building.json`, else the defaults').
- **Every building has the same number of upgrades.** Their names and art
  are each building's own, but the count is ℓ_max, which the coin schedule
  prices per building (note 88 §4b: twelve levels, the first opening the
  workshop, the rest picked in any order). The coin-schedule stage reads
  it from the building files, and the game and the stage refuse a town
  whose buildings differ.
- **Layout is one file of its own.** Positions are a whole-town composition,
  decided by looking at the whole town, and they change for different reasons
  than art. It is small (a point per node) and keyed by node id, so a change
  shows as a one-line diff.
  When the DAG grows or is recut, `python3 game/tools/place_plots.py <subject>`
  drops the plots of nodes it no longer has and stands each new node on the
  free grid cell nearest the plots of its components, moving no standing plot.
- **Monuments are one file.** A monument is a place and a puzzle, named by
  id; its art, if it has its own, is `monuments/<id>.svg`. The puzzle itself
  is code, the subject's `interfaces/src/<subject>/puzzles.ts` (`PUZZLES`,
  the contract in `interfaces/src/engine/puzzle.ts`): its move set, givens,
  solved test and metrics. Its moves say when the monument opens.

**SVG files.** A sprite is an ordinary SVG file. Its coordinate origin is the
anchor it is drawn at (the plot's point, the hall's point), so set the
`viewBox` around the origin. `width` and `height` give its size; the ground
repeats as a tile of that size. Colours may read the theme's CSS custom
properties (`var(--grass, #cfe3b4)`: give a fallback so editors show it).
The game draws the file's contents inline.

**Defaults.** Whatever a town leaves out comes from `game/content/town-defaults/`
(the same layout: `layout.json` with the growth scale, `building.json` with
the upgrades and icon spots a building without its own file gets,
`scenery/*.svg`). A building with no `building.svg` gets one
of the placeholder houses in `town-defaults/stopgap/`, tinted by its topic,
and a node with no place in `layout.json` stands on the stopgap spiral
(game/README.md choice 1). So a new DAG plays before its town is drawn, and
the loader says how many buildings are still on the stopgap.

**What the game refuses.** An art file the town would not draw (a folder
named for no node, an upgrade id not in that building's `building.json`, an unknown scenery
part) stops the load with its path, so a misnamed file is not silently
ignored. A plot for a node the DAG lacks is refused too.

The code: `game/src/content/town.ts` (`townOf`), `art.ts` (reading the SVG
files and the defaults), `load.ts` (finding each subject's folder);
`game/src/ui/Town.tsx` draws exactly what `townOf` returns.
