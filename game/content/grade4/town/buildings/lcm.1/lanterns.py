"""A lantern at each side of the door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for side in (-1, 1):
        k.box("lamp", side * 1.07, -.42, .95, .5, .26, .75, no_shadow=True, colour="#ffeea2")
        k.box("red", side * 1.07, -.42, .83, .52, .3, .12)
        k.box("red", side * 1.07, -.42, 1.7, .54, .34, .16)
