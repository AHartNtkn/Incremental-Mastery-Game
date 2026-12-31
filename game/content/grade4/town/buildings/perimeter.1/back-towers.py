"""The two little pots at the back grow into tall towers, each with a flag."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    top = B["H"] + 1.2
    for x in (-B["CORNER"], B["CORNER"]):
        B["tower"](k, x, B["BACK"], top, 1.6)
        k.box("black", x, B["BACK"], top + 1.85, .12, .12, .7)
        k.box("pink", x + (.34 if x < 0 else -.34), B["BACK"], top + 2.15, .6, .08, .38)
