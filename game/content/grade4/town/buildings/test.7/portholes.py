"""Two big round bubble windows with brass rims."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    px, v, r = P["PORT"]
    for side in (-1, 1):
        x, y = side * px, -.26
        k.disc("brass", x, y, v - y, r, .1)
        k.disc("white", x, y - .04, v - y + .04, r - .18, .1)
        k.disc("window", x, y - .08, v - y + .08, r - .3, .1)
        k.box("white", x, y - .1, v - y + .08 - (r - .3), .12, .05, 2 * (r - .3))
        k.box("white", x, y - .1, v - y + .02, 2 * (r - .3), .05, .12)
