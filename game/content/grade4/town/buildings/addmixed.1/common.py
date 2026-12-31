"""What several of this building's drawings share."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def pavilion(k, x, parts):
    """A small tin of its own behind the house's side, with a part of a pie on it."""
    k.cyl("white", x, 3.0, 0, 1.15, .25)
    k.cone("purple", x, 3.0, .25, .9, 1.1, 2.55)
    k.window(x, 1.85, .95, .65, .9)
    k.cyl("white", x, 3.0, 2.8, 1.35, .2)
    for q in parts:
        a = 90 * q
        B["wedge"](k, "bread", x, 3.0, 3.0, 1.15, .45, a, a + 90, .05)
        B["wedge"](k, "apple", x, 3.0, 3.45, .91, .06, a, a + 90, .1)
        mid = math.radians(a + 45)
        for axis, s in ((0, math.cos(mid)), (1, math.sin(mid))):
            B["wedge"](k, "lamp", x, 3.0, 3.45, .9, .12, a, a + 90, .1, slab=(axis, math.copysign(.41, s), .2))

