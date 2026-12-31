"""A little beach by the door, with a starfish."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


import math


def draw(k):
    def lay():
        for x, y, r in ((-2.9, -1.15, .8), (-2.15, -1.1, .7), (-2.55, -1.3, .65), (-1.85, -1.4, .45)):
            k.cyl("lane", x, y, 0, r, .1)
        x, y = -2.9, -1.15
        for i in range(5):
            a = math.pi / 2 + i * 2 * math.pi / 5
            for j in range(5):
                k.ball("red", x + .11 * j * math.cos(a), y + .14 * j * math.sin(a), .12, .19 - .02 * j)
        k.ball("pink", -1.9, -1.5, .14, .22)
    k.on_ground(lay)
