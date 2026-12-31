"""The heart of the fan painted teal with gold blossoms, and its two outer sticks lacquered red."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for i in range(S["PLEATS"]):
        S["pleat"](k, i, "teal", .34, S["INNER"] - .05, .55)
    for i in range(S["PLEATS"]):
        a, b = S["at"](1.0, (i + .5) * S["STEP"])
        S["prism"](k, "yellow", [(a + .17, b), (a, b + .17), (a - .17, b), (a, b - .17)], .52, colour="#ffe070")
    for t in (0, S["OPEN"]):
        S["stick"](k, "red", t, .45, S["R"] + .1, .17, .38, colour="#ff7a68")
