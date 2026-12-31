"""The upper wings grow: a broad yellow and purple rim with pearls in it, round each."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    oval, clip = W["oval"], W["clip"]
    for side in (-1, 1):
        W["cut"](k, "purple", clip(oval(3.15, 5.35, 2.45, 1.75, .45) + [(.3, 3.2), (.3, 5.0)], lo=3.42), -.55, -.34, side)
        W["cut"](k, "yellow", clip(oval(3.15, 5.35, 2.12, 1.44, .45) + [(.6, 3.6), (.6, 4.8)], lo=3.42), -.55, -.32, side)
        for x, v in ((5.0, 6.25), (5.05, 5.35), (4.55, 4.55), (3.9, 6.8)):
            W["cut"](k, "white", oval(x, v, .2, .2, n=10), -.55, -.28, side)
