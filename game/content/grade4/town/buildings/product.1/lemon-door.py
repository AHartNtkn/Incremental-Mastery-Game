"""A lemon-yellow door with a round window and a red knob."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("yellow", 0, -.19, 0, 1.14, .05, 1.52)
    B["disc"](k, "white", 0, -.24, 1.05, .3, .05)
    B["disc"](k, "window", 0, -.27, 1.05, .2, .04)
    k.box("red", .3, -.24, .5, .18, .05, .18)
