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
- `wink`, `look`, `legs` and `within` (`Pose`) shut one eye, turn the eyes aside, put the legs out (splits, a leg stretched, none at all when seated in something) and show only what is in a doorway or a window. Use them rather than taking apart what a resident is drawn with: every kind is built differently.
- `flat` is drawn on the ground under everyone. `stand` is sorted with the residents by y.
- Something thinner than a tenth of a unit needs `Dot`s, single pixels placed exactly.
- When it is done with a thing of the upgrade's own, `pose`, `flat` and `stand` are given `thing`. Draw that where your own would be, and your own when it isn't given.

**Look.** Sunny storybook pixel art: warm, clean colours and clear shapes, with no detail so fine it turns to noise. It has to read at one glance at this size, so simplify and exaggerate. A held thing is .3 to .7 units big.

**Motion.** Calm: slow and soft, never fast, flashing or distracting. Ease in and out, leave pauses, and let people blink now and then, not all at once. It should charm you when you look and go unnoticed when you don't.

**Its own.** The way people move must tell this activity from every other, even with the thing taken away. Before you begin, look at what the others in `acts/` have people do, and find a movement, a small story or a joke that none of them has. Two people should be doing different things that belong together, not the same thing twice.

**Traps.** In a side view the far arm shows above the head when raised, so keep arms low and forward there. A shadow falls to the right and back.

**On a building.** Some activities belong to one building. Their file is `<name>@<building>.ts` (`feed-the-snail@perimeter.1.ts`), and they are written in the `lives` of its `building.json`: `at` is where seat 0 stands, in the building's own units, and `how` is the story to tell. Everything else is placed from there, so take the places of walls, beds and edges from the building's drawings (`building.py` and `<upgrade>.py`, whose (0, 0, 0) is the middle of its front at the ground) and make your pictures meet them exactly. The building is one picture behind yours: nothing of it can cover what you draw, so `sunk` (`Pose`) hides the part of someone that a wall, a sill or water would. Move people with `dx` and `dy`. A `stand` piece may be anywhere, but its own picture reaches only 5 units to each side of it.

- **It is that place's own story.** Tell what `how` says, with the building's own things in the leading part. Where the story has a turn or a joke, that is what must read from the picture alone. If a part of `how` can't be shown at this size, find a simpler picture of the same joke.
- **Keep what matters in view.** Two or three people close together hide each other and what is between them. Sit or stand them behind or beside the thing, turned to us or sideways, with the thing nearer us. Don't hide the building's best parts, its numbers, or its door for long.
- **Everybody fits.** The kinds are of every height and width: look at pencil, eraser, pot, scissors and brick at least. Eyes are at a different height on each: in `hold`, `p.eyeline` tells it, and setting `p.pose.hop` there raises or lowers this one, so that eyes come just above a wall, a sill or the water for all.
- **In front of them.** Where a piece of the building must stand before someone (a tooth of a battlement, a rail, the rim of a mug, a window's frame), draw that piece again as a `stand` nearer us, as pixels copied exactly from the building's images, and say in the file where they come from. If it belongs to an upgrade that your activity doesn't need, give that `stand` its id as `needs`, and it is there only when the upgrade is.
- **Something in the building's picture that must move** (a door flapping, a flower box dripping, a pig opening its mouth) is drawn over it: cover it exactly, and end with the picture as it was.
- **Never copy the town's ground** into your pictures: it changes. If a thing on the ground must be picked up and leave bare ground behind, say so in your report instead.
- **Within its own ground.** People and things stay on the building's own floor, terrace or steps, its front edge the limit: before it runs a street with passers-by, and to the sides stand neighbors, who would hide them. Where a neighbor stands before the building, `--on` shows it, covering what it covers in the city: tell the story where it can be seen, and walk no one behind a neighbor for more than a moment.
- **Clear.** One idea at a time, big enough to see: a thought in a bubble, a number of things that can be counted, one face. No arms like sticks: whoever must reach further stands closer or on something. Cover the building's best parts only for a moment.
- **What it teaches is right.** Where a story counts, shares or measures, every number of things shown must be true at every moment.
- **Shadows.** A shadow falls flat at the height someone stands, for ever to the right and back. Up on a building that is wrong past the edge: give `s.floor` where there is a floor, for things you draw, and use `sunk` of a pixel to lose a resident's own while they climb or hang.
- **High up.** A resident's picture is 48 pixels tall, so a `hop` above 1 or so is cut off: rise with `dy` instead, which looks the same but also moves them back among the things sorted by y.
- They come out of the door, or walk up, to where seat 0 stands (or another seat), and are simply there; the act begins and ends with each at their own seat, standing, unless they are hidden there.
- **When.** An activity that isn't small belongs to two or three parts of the day that suit it, and its `loop` is 192 to 576.

**A creature** is an activity with no seats and no `when`: it is there all day, `loop` 192 or 384. Its file also exports the function that draws it in any pose (`snail` in `great-snail@perimeter.1.ts`, `crocodile` in `moat-crocodile@perimeter.1.ts`), so that the activities that meet it draw the very same creature. Such an activity names it in `instead`, with its file's name, and is then the only one drawing it: its `loop` is the creature's, or some times that, and it begins and ends with the creature as it is at its own frame 0.

**A small moment** has no `when`, and one seat unless its story needs two. Someone near does it once and goes back to what they were doing, so it is one short story, 5 to 25 seconds, that begins and ends with them standing where they came in.

The castle's (`*@perimeter.1.ts`), the pencil shop's (`*@lowest.2.ts`) and the cocoa baths' (`*@tomixed.1.ts`) are the measure of what is good. Look in the list of files for one that does something like yours (a window, a door, a slide, water, someone sitting high up) and read how.

**Looking at it.** `npx tsx tools/life/preview.ts <subject> act <name> <out.png> [kinds, comma separated, one per seat]` shows six moments. Add `--frames 0,8,16` to choose the moments, `--seats 1` for how it looks before company comes, `--on <building>` to see it where it happens (do, for anything that belongs to a building; without it you see nothing of whether it fits), and `--thing` to see it with a stand-in for a building's own thing. Look at the picture as critically as an art director would, with tall and short kinds. Fix what isn't clear or lovely, and look again. `npx tsc --noEmit | grep acts/<name>` must print nothing. When you think it's done, ask whether any part of it is something you aren't proud of. If so, it isn't done.

Write only your own file. Put scratch files and pictures in a new folder from `mktemp -d`. If a tool here is wrong, say so in your report instead of changing it.
