# Making one activity

An activity is something the city's residents do. The city is a classroom that is a city: its residents are classroom things (a pencil, a crayon, a brick, a milk carton...), about 8 to 10 pixels wide and 15 to 25 tall. You make ONE activity, in one file, `content/<subject>/town/life/acts/<name>.ts` (paths here are from `game/`). It must suit every kind of resident, so it never mentions one.

Read `src/life/figure.ts` first (`Act`, `Pose`, `Thing`: what your file exports and what a pose may ask for), then `Solids` in `src/life/draw.ts` (the shapes) and the colours in `src/life/look.ts`. `acts/water.ts`, `acts/dance.ts` and `acts/hopscotch.ts` are good examples.

**Space.** One unit is 10 pixels. x runs right, y away from us, z up, and (0, 0) is the middle of the activity. The camera looks 45 degrees down, so a unit of height or of depth is 7 pixels on screen.

**What it needs**
- `loop`: frames, 12 a second, 24 to 192 (up to 480 for a creature, a small moment or a long story on a building), long enough for a small story. The last leads into the first without a jump.
- `seats`: at least 1.5 apart. The first `least` must come for it to happen. Nothing may depend on the later ones, who join as company.
- `when`: as your task gives it. The parts of the day are morning, recess, lunch, clubs and evening.
- `pose(seat, k)`: what each one is doing at frame k. A hand is given from its shoulder; arms are about .4 long and never more than .55.
- What is held up to the eyes goes at `p.eyeline` (`Hold` in figure.ts).
- `flat` is drawn on the ground under everyone. `stand` is sorted with the residents by y.
- Something thinner than a tenth of a unit needs `Dot`s, single pixels placed exactly.
- When it is done with a thing of the upgrade's own, `pose`, `flat` and `stand` are given `thing`. Draw that where your own would be, and your own when it isn't given.

**Look.** Sunny storybook pixel art: warm, clean colours and clear shapes, with no detail so fine it turns to noise. It has to read at one glance at this size, so simplify and exaggerate. A held thing is .3 to .7 units big.

**Motion.** Calm: slow and soft, never fast, flashing or distracting. Ease in and out, leave pauses, and let people blink now and then, not all at once. It should charm you when you look and go unnoticed when you don't.

**Its own.** The way people move must tell this activity from every other, even with the thing taken away. Before you begin, look at what the others in `acts/` have people do, and find a movement, a small story or a joke that none of them has. Two people should be doing different things that belong together, not the same thing twice.

**Traps.** In a side view the far arm shows above the head when raised, so keep arms low and forward there. A shadow falls to the right and back.

**On a building.** Some activities belong to one building. Their file is `<name>@<building>.ts` (`feed-the-snail@perimeter.1.ts`), and they are written in the `lives` of its `building.json`: `at` is where seat 0 stands, in the building's own units, and `how` is the story to tell. Everything else is placed from there, so take the places of walls, beds and edges from the building's drawings (`building.py` and `<upgrade>.py`, whose (0, 0, 0) is the middle of its front at the ground) and make your pictures meet them exactly. The building is one picture behind yours: nothing of it can cover what you draw, so `sunk` (`Pose`) hides the part of someone that a wall, a sill or water would. Move people with `dx` and `dy`. A `stand` piece may be anywhere, but its own picture reaches only 5 units to each side of it.

**A creature** is an activity with no seats and no `when`: it is there all day. Its file also exports the function that draws it in any pose, so that the activities that meet it draw the very same creature. Such an activity names it in `instead`, and is then the only one drawing it: it begins and ends with the creature as it is at its own frame 0.

**A small moment** has no `when`. Someone near does it once and goes back to what they were doing, so it is one short story, 5 to 20 seconds, that begins and ends with them standing where they came in.

**Looking at it.** `npx tsx tools/life/preview.ts <subject> act <name> <out.png> [kinds, comma separated, one per seat]` shows six moments. Add `--frames 0,8,16` to choose the moments, `--seats 1` for how it looks before company comes, `--on <building>` to see it where it happens (do, for anything that belongs to a building; without it you see nothing of whether it fits), and `--thing` to see it with a stand-in for a building's own thing. Look at the picture as critically as an art director would, with tall and short kinds. Fix what isn't clear or lovely, and look again. `npx tsc --noEmit | grep acts/<name>` must print nothing. When you think it's done, ask whether any part of it is something you aren't proud of. If so, it isn't done.

Write only your own file. Put scratch files and pictures in a new folder from `mktemp -d`. If a tool here is wrong, say so in your report instead of changing it.
