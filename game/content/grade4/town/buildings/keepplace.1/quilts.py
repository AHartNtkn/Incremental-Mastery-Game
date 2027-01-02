"""Red quilts with yellow spots, the sheet turned down over each."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for c in P["PAIRS"]:
        k.box("red", c, -.36, 3.95, 1.64, .78, .78)
        k.rod("white", c, .03, 4.76, .2, 1.68)
        for s in (-.42, .42):
            k.disc("yellow", c + s, -.4, 4.3, .2, .04)
