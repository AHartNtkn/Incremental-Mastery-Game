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
- One maker designs the building and all twelve of its upgrades together, before drawing either.
- A number or a sum on a sign must be right, and big enough to read from the street: `letter=2`.
- A line drawn in the air, such as a chalk outline, is at least .3 thick and has `no_shadow=True`.

## A good upgrade

- It is something added to this building, made of the same neighborhood's things. It is easy to see at once that something is new.
- It has a place of its own, planned with the building. The upgrades can be bought in any order, so the tool refuses one that covers another. The places are the roof, the walls, each side of the building and the front yard.
- It still leaves the building's idea clear when all twelve are there.

## To learn from

In `game/content/grade4/town/buildings/`: `group40.1` (the crane yard, with three of its upgrades), `compare.1`, `multiply.1`, `grow.1`, `fits-abc`, `unknown.1`, `undo.3`, `value.1`, `run.1`, `gcd.1`, `addmixed.1`, `todecimal.1` and `trianglebysides.1`. They show how the tool is used and how much detail is right. Don't copy their shapes.
