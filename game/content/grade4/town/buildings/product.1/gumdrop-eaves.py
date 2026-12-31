"""A row of fat gumdrops along the front of the roof."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        for i, m in enumerate(("yellow", "pink", "green")):
            x = s * (.98 + i * .38)
            k.cyl("white", x, .14, B["H"] + .25, .18, .08)
            k.ball(m, x, .14, B["H"] + .46, .2, 1.15)
