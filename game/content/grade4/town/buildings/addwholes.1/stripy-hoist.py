"""The hoist painted like a stick of candy."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    H, post, hook = B["H"] + .35, B["POST"], B["HOOK"]
    z, i = H, 0
    while z < hook + .2:
        h = min(.6, hook + .2 - z)
        k.box("white" if i % 2 else "red", post, .86, z, .34, .34, h)
        z, i = z + h, i + 1
    x, i = -.2, 0
    while x < post - .2:
        w = min(.45, post - .2 - x)
        k.box("white" if i % 2 else "red", x + w / 2, .5, B["HOOK"] - .07, w, .5, .32)
        x, i = x + w, i + 1
