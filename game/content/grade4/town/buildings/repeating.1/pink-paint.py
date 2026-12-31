"""The bare little house painted pink, with a box of flowers under each window."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    # leaving the place of the golden doorway
    for s in (-1, 1):
        k.box("pink", s * 1.85, .525, 0, 2.1, .025, 2.0, no_shadow=True)
        x = s * 1.95
        k.box("terracotta", x, .25, .34, 1.4, .25, .3)
        for i, mat in enumerate(("red", "yellow", "white")):
            k.ball("leaf", x - .42 + .42 * i, .36, .66, .24)
            k.ball(mat, x - .42 + .42 * i, .2, .76, .17)
