"""Add fractions: a smoothie bar that is a giant blender. Its jar, marked in sixths, holds a half of strawberry and a
third of banana: five sixths."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("smoothie.py")))


def draw(k):
    mint, roof, foot, top = S["MINT"], S["ROOF"], S["FOOT"], S["TOP"]
    slope = .1
    n = (1 + slope * slope) ** .5
    k.poly("white", [((0, -1, 0), 0), ((0, 1, 0), 2.5), ((0, 0, -1), 0), ((0, 0, 1), 2.5),
                     ((1 / n, 0, slope / n), 2.85 / n), ((-1 / n, 0, slope / n), 2.85 / n)], (-2.85, 0, 0), (2.85, 2.5, 2.5), **mint)
    k.box("white", 0, -.1, 2.5, 5.2, 2.7, .25, **roof)
    k.door(0, -.02, w=1.2, h=1.8, mat="red")
    k.windows((-1.75, 1.75), 0, .75, .8, .9)

    # the socket the jar stands in, and the jar: three sixths of strawberry and two of banana
    k.box("white", 0, .05, S["ROOFTOP"], 3.4, 1.7, foot - S["ROOFTOP"] - .2, **mint)
    S["glass"](k, 0, .15, 2.3, 3.7, 1.5, 6, [(3, S["BERRY"]), (2, S["MANGO"])], lip=.05)
    # its lid
    k.box("black", 0, .2, top + .05, 3.8, .9, .36, no_shadow=True)
    k.box("black", 0, .35, top + .41, 1.3, .6, .42, no_shadow=True)
