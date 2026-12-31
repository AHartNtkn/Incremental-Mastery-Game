"""The left window filled with a tower of bright blocks."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s["sill"](k, -1.95)
    for x, z, mat in ((-2.3, .88, "green"), (-1.62, .88, "blue"), (-1.96, 1.54, "red")):
        k.box(mat, x, -.32, z, .64, .2, .66)
