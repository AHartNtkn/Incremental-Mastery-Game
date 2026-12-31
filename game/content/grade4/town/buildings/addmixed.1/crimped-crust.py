"""The big pie's edge pinched all the way round."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    r = B["BIG"]
    for cx, cy, z, q in B["QUARTERS"]:
        for i in range(5):
            t = math.radians(90 * q + 90 * (i + .5) / 5)
            k.ball("card", cx + (r + .02) * math.cos(t), cy + (r + .02) * math.sin(t), z + B["THICK"] - .02, .29, .9)
