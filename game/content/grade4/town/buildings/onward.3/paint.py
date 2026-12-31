"""The lodge painted bluebird blue."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    def wall(x0, x1, z0, z1):
        k.box("blue", (x0 + x1) / 2, -.02, z0, x1 - x0, .02, z1 - z0, no_shadow=True)
    left, right = -3.34, B["SPLIT"]
    wall(left, -3.2, .2, 2.3)
    wall(-3.2, -1.5, .2, .5)
    wall(-3.2, -1.5, 1.9, 2.3)
    wall(-1.5, -.9, .2, 2.3)
    wall(.9, right, .2, 2.3)
