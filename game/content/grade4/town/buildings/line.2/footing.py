"""A red brick footing along the front."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for a, b in ((-3.82, S["DOOR"] - .82), (S["DOOR"] + .82, 3.82)):
        k.box("terracotta", (a + b) / 2, -.1, 0, b - a, .1, .4)
