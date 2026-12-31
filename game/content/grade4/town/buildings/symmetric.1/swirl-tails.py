"""The lower wings grow: a broad rim round each, ending in a curled tail."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    oval, clip = W["oval"], W["clip"]
    for side in (-1, 1):
        cut = lambda mat, pts, front: W["cut"](k, mat, pts, -.55, front, side)
        cut("purple", clip(oval(2.7, 2.05, 2.05, 1.55, -.4) + [(.3, 3.4), (.3, 1.0)], hi=3.38), -.36)
        cut("yellow", clip(oval(2.7, 2.05, 1.82, 1.33, -.4) + [(.6, 3.0), (.6, 1.4)], hi=3.38), -.33)
        cut("purple", oval(3.6, .95, .8, .38, -.8), -.37)
        cut("purple", oval(3.95, .5, .42, .42), -.35)
        cut("yellow", oval(3.95, .5, .17, .17, n=10), -.3)
