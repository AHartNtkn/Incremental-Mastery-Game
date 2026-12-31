"""Rolling Waves: the sky and the top of the water, one wave after another."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        S["rect"](k, "bluechalk", side, 0, S["HIGH"] + .02, S["EDGE"], S["H"] - S["M"], .03, thick=.05)
        S["rect"](k, "blue", side, 0, S["HIGH"] + .02, S["EDGE"], S["HIGH"] + .34, .05, thick=.02)
        for i in range(4):     # one wave after another, each curling the same way out from the fold
            s = .05 + i * .74
            S["leaf"](k, "blue", side, [(s, S["HIGH"] + .3), (s + .74, S["HIGH"] + .3), (s + .52, S["HIGH"] + .68), (s + .3, S["HIGH"] + .66)], .06, thick=.02)
