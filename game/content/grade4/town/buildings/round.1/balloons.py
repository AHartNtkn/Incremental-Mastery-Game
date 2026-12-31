"""A bunch of balloons tied to the halfway sign."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x, up, mat in ((-1.5, 4.3, "white"), (-.8, 3.85, "red"), (-1.5, 3.25, "green")):
        z = B["HIGH"] + up
        k.rope(-.8, B["HIGH"] + 2.15, x, z - .5, .7, "black", r=.08)
        k.ball(mat, x, .72 - up / 10, z, .48, 1.15, no_shadow=True)
        k.ball("cream", x - .18, .2 - up / 10, z + .22, .13, no_shadow=True)
