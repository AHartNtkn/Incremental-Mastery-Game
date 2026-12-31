"""A fat crayon standing guard on each side of the door."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x, mat in ((-1.17, "red"), (1.17, "red")):
        p["crayon"](k, mat, x, -.35, 0, 1.35, .25)
