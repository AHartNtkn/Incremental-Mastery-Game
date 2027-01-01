"""The cabin's plank walls painted teal, with pale wood left round the windows."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    E, H = B["EAVE"], B["HALF"] - .03
    # everywhere but the door, the windows and the shutters' places
    for x0, x1, z0, z1 in ((-H, -2.37, 0, E), (-.74, .74, 2.05, E), (2.37, H, 0, E), (-2.37, -.74, 0, .55), (.74, 2.37, 0, .55),
                           (-2.37, -.74, 1.98, E), (.74, 2.37, 1.98, E)):
        k.box("teal", (x0 + x1) / 2, -.02, z0, x1 - x0, .03, z1 - z0)
