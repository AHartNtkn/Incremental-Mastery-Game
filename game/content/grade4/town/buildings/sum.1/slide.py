"""A yellow slide down from the ones floor, toward us."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def bed(mat, x0, x1, top, thick, shift=.45):
        """A plank sloping down toward us and out to the right, from z = top at the wall to the ground."""
        far, near, drop = .2, -1.75, (top - .35) / 1.75
        l, s = math.hypot(1, drop), shift / 1.95
        n = math.hypot(1, s)
        k.poly(mat, [((-1 / n, -s / n, 0), -(x0 + s * far) / n), ((1 / n, s / n, 0), (x1 + s * far) / n),
                     ((0, -1, 0), -near), ((0, 1, 0), far),
                     ((0, -drop / l, 1 / l), top / l), ((0, drop / l, -1 / l), (thick - top) / l), ((0, 0, -1), 0)],
               (x0, near, 0), (x1 + shift, far, top + .5))
    bed("yellow", 4.04, 4.62, 2.3, .3, .24)
    bed("red", 3.92, 4.07, 2.65, .55, .24)
    bed("red", 4.6, 4.76, 2.65, .55, .24)
    k.box("red", 4.34, -.05, 2.2, .84, .3, .5)     # the hump to sit on at the top
    k.box("metal", 4.34, .1, 0, .2, .15, 2.2)
