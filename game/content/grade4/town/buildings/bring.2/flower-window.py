"""Shutters and a box of flowers for the big window."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        k.box("purple", B["WINDOW"] + s * .64, -.14, .62, .2, .1, 1.05)
    k.box("terracotta", B["WINDOW"], -.3, .3, 1.55, .25, .24)
    for i in range(4):
        x = B["WINDOW"] - .58 + i * .39
        k.ball("leaf", x, -.3, .58, .2)
        k.ball(("pink", "yellow")[i % 2], x, -.42, .74, .17)
