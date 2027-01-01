"""The lathe that turns the next doll, half made."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x, y = -2.75, -1.55
    for e in (-.85, .85):
        k.box("metal", x + e, y, 0, .24, .4, .95)
    k.box("darkwood", x, y, 0, 1.9, .4, .2)
    k.rod("metal", x, y + .2, .7, .09, 1.5)
    k.rod("lightwood", x - .3, y + .2, .7, .34, .6)
    k.rod("bread", x + .2, y + .2, .7, .24, .4)
    k.ball("bread", x + .52, y + .2, .7, .24)
    k.disc("red", x + .97, y - .08, .7, .3, .12)
