"""A row of yellow bobbles round the front of the funnel."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    CY = B["CY"]
    for a in range(222, 319, 16):
        t = math.radians(a)
        k.ball("yellow", 2.1 * math.cos(t), CY + 2.1 * math.sin(t) - .05, 7.05, .23, no_shadow=True)
