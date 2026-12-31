"""The painter's great wooden palette, laid out on the ground with four fat dabs."""
import runpy
from pathlib import Path



H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    for x, y, r in ((-2.55, -.88, .55), (-2.05, -.9, .52)):
        k.cyl("lightwood", x, y, 0, r, .16)
    for x, y, mat in ((-2.85, -.9, "red"), (-2.45, -.6, "yellow"), (-1.95, -.66, "blue"), (-1.8, -1.12, "green")):
        k.ball(mat, x, y, .2, .24, .7)
    k.cyl("darkwood", -2.45, -1.15, .1, .19, .08)
