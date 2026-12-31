"""Rows of tiles on the roof that is left."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    for x in (-3.2, -1.55, -.75):
        k.box(B["ROOF"], x, -.37, B["roof_z"](x) + .24, .13, 2.9, .1, no_shadow=True, colour="#9e3443")
