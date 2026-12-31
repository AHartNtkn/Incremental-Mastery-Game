"""A red cape flying out behind the kangaroo."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    z = B["ROO"]
    for i in range(12):   # a wide fan of folds streaming out behind
        t = i / 11
        k.leaning("red", .4, z + 1.25 - .4 * t, 2.9 - .5 * t, z + .9 - 1.8 * t, .85, .34, .12, no_shadow=True)
    k.ball("yellow", .25, -.2, z + 1.3, .2)
