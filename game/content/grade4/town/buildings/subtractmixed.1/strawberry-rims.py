"""A white rim on every glass, with a strawberry stuck on it."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x, full in zip(S["XS"], S["FULL"]):
        y, H = S["GLASS_Y"], S["TALL"]
        k.cyl("white", x, y, H, .65, .141)
        k.cyl("pink" if full else "blue", x, y, H + .141, .48, .02)
        S["berry"](k, x + .2, y - .65, H - .3, .5)
