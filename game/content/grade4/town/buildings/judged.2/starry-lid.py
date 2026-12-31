"""The lid painted red, with two golden stars."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s["lid"](k, "red", s["NEAR"])
    for x in (-1.75, -.15):
        s["star"](k, x, 1.05, s["lid_height"](x) + .2, .64)
