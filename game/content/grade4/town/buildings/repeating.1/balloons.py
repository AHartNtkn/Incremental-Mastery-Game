"""Bunches of balloons tied to both ends of the floor: red, yellow, green."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        for mat, dx, z, y in (("red", .14, 5.3, 1.7), ("yellow", .5, 4.5, 1.6), ("green", .08, 3.85, 1.5)):
            x = s * (5.08 + dx)
            k.rope(s * 5.0, 2.9, x, z - .4, y + .1, mat="black", r=.07)
            k.ball(mat, x, y, z, .4, 1.15)
