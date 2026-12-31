"""White corner posts, as a toy box has."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in (-1.18, 1.18):
        k.box("cream", x, -.15, 0, .3, .3, s["H"] - .55)
        k.box("red", x, -.17, 0, .3, .1, .45)
