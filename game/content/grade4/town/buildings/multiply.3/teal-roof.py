"""A teal roof deck."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("teal", -1.125, -.2506, B["WALL"], 7.75, 3.4, .4006)
