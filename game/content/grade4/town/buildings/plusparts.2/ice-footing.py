"""A footing of big ice blocks along the foot of the house."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    half = S["W"] / 2
    for side in (-1, 1):
        a = .83
        k.box("white", side * (half + a) / 2, -.11, 0, half - a, .07, .5, colour=S["SNOW"])
        for i, dx in enumerate((.6, 1.3)):
            k.box("white", side * (a + dx), -.13, .25 * i, .1, .03, .27, colour="#5b86c2", no_shadow=True)
        k.box("white", side * (half + a) / 2, -.13, .22, half - a, .03, .1, colour="#5b86c2", no_shadow=True)
