"""A coat of royal purple over all the cardboard, and sunny yellow shutters to go with it."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    H["wall"](k, "purple", H["R"] + .02, -.12, .06, short=.1)
    for side in (-1, 1):     # the ground floor, round the windows and clear of the doorway
        for x0, x1, z0, z1 in ((1.12, 1.4, 0, 2.24), (2.6, 2.9, 0, 2.24), (1.4, 2.6, 0, .56), (1.4, 2.6, 1.84, 2.24)):
            k.box("purple", side * (x0 + x1) / 2, -.04, z0, x1 - x0, .05, z1 - z0, no_shadow=True)
        for edge in (-.74, .74):
            k.box("yellow", side * 2.0 + edge, -.14, .6, .28, .1, 1.2, no_shadow=True)
        k.box("white", side * 2.0, -.2, .44, 1.76, .2, .14, no_shadow=True)
