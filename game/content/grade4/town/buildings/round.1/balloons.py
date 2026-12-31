"""A big red balloon on a long white string tied to the halfway sign."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    knot = -1.02, B["HIGH"] + 2.05           # tied to the sign's frame
    x, z = -1.36, B["HIGH"] + 4.3
    k.rope(*knot, x, z - .75, .35, "white", r=.14)
    k.ball("red", x, .2, z, .62, 1.15, no_shadow=True)
    k.ball("white", x - .24, -.34, z + .28, .16, no_shadow=True)
    k.ball("yellow", knot[0], .3, knot[1], .2, no_shadow=True)      # the knot
