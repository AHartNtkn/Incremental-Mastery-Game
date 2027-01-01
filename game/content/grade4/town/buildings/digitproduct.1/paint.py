"""Plum-purple walls with sunny yellow shutters."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    cuts = [(S["DOOR"] - .96, S["DOOR"] + .96, -1, 2.6)]
    for x in S["WINDOWS"]:
        cuts.append((x - .62, x + .62, .45, 2.04))
    S["paint"](k, "purple", cuts, -3.8, 3.8, .45, 2.3)
    for x in S["WINDOWS"]:
        for side in (-.71, .71):
            k.box("yellow", x + side, -.1, 1.14, .24, .1, .98)
