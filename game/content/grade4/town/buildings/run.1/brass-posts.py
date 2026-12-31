"""Golden bands round the two jar posts and golden beads round their shelves."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        for z in (1.9, 2.6):
            k.cyl("brass", s * 3.0, B["SIDE"], z, .45, .42)
        for a in range(240, 301, 30):
            t = math.radians(a)
            k.ball("yellow", s * 3.0 + 1.05 * math.cos(t), B["SIDE"] + 1.05 * math.sin(t), B["SHELF"] - .05, .2, no_shadow=True)
