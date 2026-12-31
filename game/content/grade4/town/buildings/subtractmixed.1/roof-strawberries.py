"""A long planter of ripe strawberries along the shop roof."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("terracotta", -2.45, .2, 3.2, 4.0, .45, .4)
    for i in range(7):
        x = -4.15 + i * .57
        k.ball("leaf", x, .42, 3.72, .3)
        k.ball("red", x + (.12 if i % 2 else -.12), .15, 3.6 + .14 * (i % 2), .2)
