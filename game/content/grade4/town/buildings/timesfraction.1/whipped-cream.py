"""Swirls of whipped cream along the eave."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    H = J["H"]
    for i in range(15):
        x = -3.99 + i * .57
        k.ball("white", x, -.2, H + .26 - (.03 if i % 2 else 0), .3 if i % 2 == 0 else .22, .85)
