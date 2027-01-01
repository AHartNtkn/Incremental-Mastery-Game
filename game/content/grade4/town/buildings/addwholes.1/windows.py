"""A round window each side of the door, cut like a slice."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (-1.25, 1.25):
        k.disc("cream", x, -.08, 1.15, .52, .1)
        k.disc("window", x, -.14, 1.15, .36, .1)
        k.box("cream", x, -.18, .8, .1, .06, .7, no_shadow=True)
        k.box("cream", x, -.18, 1.1, .7, .06, .1, no_shadow=True)
