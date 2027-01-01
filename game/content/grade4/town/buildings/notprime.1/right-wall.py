"""The right of the ground floor: sky-blue paint and a shop window full of marbles."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("paint.py")))
B = P["B"]


def draw(k):
    P["paint"](k, lambda x, v: x >= 0 and v < B["along"](B["LOWER"], x), ("door", "nook"))
    k.box("white", 2.15, -.1, .2, 2.0, .1, 1.45)
    k.box("window", 2.15, -.16, .34, 1.75, .1, 1.17)
    for i, mat in enumerate(("red", "yellow", "green")):
        B["marble"](k, 1.6 + i * .55, .65, .27, mat, y=-.45)
