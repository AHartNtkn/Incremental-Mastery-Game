"""The left of the ground floor: sky-blue paint and a shuttered window."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("paint.py")))
B = P["B"]


def draw(k):
    P["paint"](k, lambda x, v: x < 0 and v < B["along"](B["LOWER"], x), ("door", "lift"))
    x = -2.15
    k.window(x, 0, .35, .8, .9)
    for s in (-1, 1):
        k.box("orange", x + s * .7, -.1, .25, .3, .1, 1.1)
