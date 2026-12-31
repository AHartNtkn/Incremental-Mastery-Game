"""A red band round the edge of the floor, set with lamps."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    a, cy, bb = b["A"], b["CY"], b["B"]
    n = 90
    for i in range(n):
        x = -3.9 + 7.8 * (i + .5) / n
        y = cy - bb * math.sqrt(1 - (x / a) ** 2)
        k.box("red", x, y - .09, 2.6, 7.8 / n + .02, .08, .42, no_shadow=True)
    for i in range(-5, 6):
        x = i * .72
        y = cy - bb * math.sqrt(1 - (x / a) ** 2)
        k.disc("lamp", x, y - .15, 2.81, .17, .06, no_shadow=True)
