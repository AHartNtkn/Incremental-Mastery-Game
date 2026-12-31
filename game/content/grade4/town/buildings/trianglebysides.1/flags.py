"""A red flag on each of the three poles."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x, y, z, h in T["POLES"].values():
        k.poly("red", [((-1, 0, 0), -x), ((.45, 0, .9), .45 * (x + .8) + .9 * (z + h - .38)), ((.45, 0, -.9), .45 * (x + .8) - .9 * (z + h - .38)), ((0, -1, 0), -y), ((0, 1, 0), y + .1)],
               (x, y, z + h - .85), (x + .8, y + .1, z + h + .1))
