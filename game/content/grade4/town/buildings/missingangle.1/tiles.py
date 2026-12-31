"""A round roof of orange tiles over the gable, and no more flat top."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    WALL = H["WALL"]
    for a0, a1 in ((H["GAP"][1], 180), (0, H["GAP"][0])):
        H["arc"](k, H["ROOF"], a0, a1, WALL + .02, WALL + .55, front=.02, depth=.7, no_shadow=True)
        H["arc"](k, "white", a0, a1, WALL + .02, WALL + .16, front=.06, depth=.1, no_shadow=True)
    for side in (-1, 1):
        k.ball("brass", side * (WALL + .3), 1.0, H["CZ"] - .05, .24, no_shadow=True)
