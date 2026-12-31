"""Squares painted on the ground to queue on, in threes: twelve places."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def squares():
        for group, mat in zip((-2.85, -1.55, 1.55, 2.85), ("yellow", "pink", "pink", "yellow")):
            for i in (-1, 0, 1):
                k.box(mat, group + i * .4, -1.85, 0, .3, .75, .1)
    k.on_ground(squares)
