# The look

This is for whoever draws a building, an upgrade or a piece of scenery. The look is one thing across the whole town, so most of it is fixed in `look.py` and nobody chooses it again. What you choose is what stands there: its shapes, its materials and its idea.

## What is fixed

| | |
|---|---|
| Pixels | One pixel of art is one unit of the town. Nothing is ever scaled, turned or smoothed after it is drawn. |
| Camera | Straight at the front, looking down at 45 degrees, with no perspective. You see fronts and tops, never sides. |
| Size | You draw in units of 10 pixels. A door is 1.2 wide and 1.8 tall. A unit of height and a unit of depth each take 7 pixels. |
| Light | One sun over your left shoulder. Tops are bright, fronts are a step darker, shadows fall back and to the right. |
| Shading | Five steps. Shadows lean to purple, bright tops to honey. There are no gradients. |
| Outlines | An edge that stands in front of something is drawn in a darker shade of its own colour. There is no black line. |
| Palette | The 72 colours in `look.py`. Every pixel is one of them. |

## How to draw one

1. Run `python3 game/tools/art/draw.py <subject> <skill> brief`, or `brief <upgrade id>` for an upgrade. It tells you the skill, its rule, its neighborhood and what already stands there.
2. Write `building.py`, or `<upgrade id>.py`, in the building's folder: a line saying what it is, then `draw(k)`. The point (0, 0, 0) is the middle of the building's front, on the ground. x runs right, y away from us, z up. `k` has the solids (`scene.py`) and the shared parts, such as doors, windows, awnings and flags (`kit.py`). The materials are listed in `look.py`.
3. Run `draw.py <subject> <skill> preview out.png` and look at it. The last picture shows it in its street at the size it is seen in the game: it has to be clear there, not only large. Change it and look again until you'd be proud of it. Then run `draw.py <subject> <skill>` to make the images.

## A good building

- It is a building in a city, made out of its neighborhood's things. The reference buildings are a warehouse that is a chest of drawers, a house that is a pie, and a courthouse built of chalk.
- Its idea comes from what the skill does, not from its name. "Add one column" is a yard whose crane sets the last cube on a rod of ten. If you can't say in one sentence how the building shows the skill, find another idea.
- You can tell it from every other by its outline alone. Look at what stands in the neighborhood already, and make a different shape.
- It has one big shape, two or three middle ones, and a few small details. Anything thinner than .1 disappears.
- It has a door on the ground, facing us, at the same size as everyone's, and usually windows. They make a pencil sharpener read as a house.
- It uses two or three main colours and one bright accent. Its walls should stand out from its neighborhood's ground.
- It fits its plot. Plots are 8, 10 or 12 units wide, and the building with all its upgrades stays inside. The building alone is about 3 narrower. It is 3 to 4.5 deep, with 2 units of front yard for upgrades. It can be 11 tall, but above 8 only the middle third of the plot rises, so that the doors behind stay in view.
- One maker designs the building and all twelve of its upgrades together, as below.
- A number or a sum on a sign must be right, and big enough to read from the street: `letter=2`.
- A line drawn in the air, such as a chalk outline, is at least .3 thick and has `no_shadow=True`.

## A building and its twelve upgrades

They are one place, seen growing. So the finished place comes first, and the upgrades are what it is divided into.

1. Say in one sentence what place this becomes: who comes here, and for what.
2. Draw the finished place as one picture, in one scratch file, and look at it with `draw.py <subject> <skill> finished <drawing.py> <out.png>`. Someone who has never seen it should know at once what it is. It has one thing the eye goes to first, and everything else is quieter and leads there. It keeps to the building's two or three colours and one accent. It has calm stretches of plain wall, roof and ground. Go no further until it is right.
3. Take the building out of it: what stands on the first day, complete by itself.
4. Divide the rest into twelve steps. A step may be a large part of the building, such as another floor, a wing, a porch or a tower. It may make what is there more beautiful, such as a mural, a tiled roof, shutters or a hedge along the whole front. Or it may be one part of something that several steps build up, such as a court's surface, then its lines, its net and its seats. Things that belong together touch, line up or repeat.
5. Residents get the few activities this place is for, and no more. One may need several upgrades before it starts, and most upgrades need none.
6. When the picture is settled, look at it again and ask what somebody would be tempted to do there: peek round a battlement, fall in the moat, tap the snail's eye. Think of many and keep the few that make you laugh. These small moments use what is already drawn. One may add something only if the picture stays as calm as it was, such as a crocodile's eyes in a moat that was there anyway.

- Never twelve separate objects standing about. If a step could stand beside any other building just as well, it doesn't belong.
- Upgrades are bought in any order. So each looks right with any of the others missing, and the tool refuses one that covers another: they may touch, but not overlap.
- It is easy to see at once that something is new, though not always that it is large.
- Each step also has to look finished alone: a floor has no holes waiting for its spots, a string of lights hangs on something that was there from the first day, a stage is one stage without its carpet.
- What fails most often is a step that is there but can't be seen: a mat the colour of the ground, a dark thing on a dark wall, windows at the very edge, a small brass blob that was meant to be a telescope. Give it contrast, or make it larger.

## Its upkeep

While its review is due, a building needs tending: tall grass, fallen leaves, graffiti, cobwebs, mud or litter. Say which suits it with `"upkeep"` in its `building.json`. `upkeep.py` draws it from the building's own picture, each time the building is drawn. Graffiti needs a plain stretch of wall that stays plain with every upgrade.

## To learn from

Nine buildings with all their upgrades set the standard: `perimeter.1` (a snail's garden house that grows into a flowerpot castle), `round.1`, `bring.2`, `gone.1`, `prime.2`, `lowest.2`, `tomixed.1`, `over.1` and `symmetric.1`. For single buildings, in `game/content/grade4/town/buildings/`: `group40.1` (the crane yard, with three of its upgrades), `wholes.1`, `multiply.1`, `grow.1`, `tooshort.1`, `addend.1`, `undo.3`, `value.1`, `run.1`, `gcd.1`, `addmixed.1`, `todecimal.1` and `trianglebysides.1`. They show how the tool is used and how much detail is right. Don't copy their shapes.
