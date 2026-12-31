"""A grand golden doorway with a round top."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("brass", 0, .3, 0, 1.6, .12, 2.02)
    k.box("red", 0, .24, 0, 1.16, .08, 1.76)
    k.disc("yellow", .3, .18, .9, .14, .06)
