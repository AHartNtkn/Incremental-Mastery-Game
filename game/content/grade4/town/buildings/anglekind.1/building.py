"""Acute, right or obtuse: a little fan theatre. A great paper fan stands open on its roof, wider than the square
corner of the set square at its pivot."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    E = S["HALF"]
    S["walls"](k, -E, E)
    S["post"](k, -E + .13)
    S["post"](k, E - .13)
    k.door(0, 0)
    for i in range(S["PLEATS"]):     # plain folded paper
        S["pleat"](k, i, "white", 0, S["R"], .6 + .02 * (i % 2), None if i % 2 else "#ffffff", scallop=True)
        if i:
            S["stick"](k, "tape", i * S["STEP"], .3, S["R"], .045, .57)
    for t in (0, S["OPEN"]):
        S["stick"](k, "wood", t, 0, S["R"] + .1, .17, .4)
    S["set_square"](k, "yellow", .2, "darkwood", colour="#ffd98a")
    S["prism"](k, "brass", [S["at"](.34, t) for t in range(0, 360, 45)], -.02)
    S["prism"](k, "black", [S["at"](.11, t) for t in range(0, 360, 45)], -.07)
