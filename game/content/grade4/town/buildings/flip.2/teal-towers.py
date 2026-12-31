"""A tall teal tower at each end, a square friend looking out of it: the third in each row."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        x = side * S["SQUARE"]
        k.box("teal", x, .6, 0, 1.5, 1.0, 4.6)
        k.box("cream", x, .5, 4.55, 1.56, 1.15, .3)
        k.gable("red", x, .6, 4.85, 1.5, 1.0, 1.0, ridge="x")
        S["eyes"](k, x, side, 3.55, apart=.35, y=.52)
        k.window(x, .6, 1.3, .8, 1.0)
