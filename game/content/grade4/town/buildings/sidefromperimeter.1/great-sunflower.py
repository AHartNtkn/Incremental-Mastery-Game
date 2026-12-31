"""The sunflower grows to fill the picture, and smiles."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for i in range(12):
        a = i * math.pi / 6
        round_(k, "yellow", 9.5 * math.cos(a), 21 + 9.5 * math.sin(a), 4, .1 + .002 * i)
    round_(k, "orange", 0, 21, 9.5, .16)
    round_(k, "cocoa", 0, 21, 7.5, .2)
    for x in (-4, 2):
        flat(k, "black", x, 21, 2, 3, .25)
        flat(k, "white", x, 23, 1, 1, .28)
    for x, h in ((-4, 18), (-3, 17), (-2, 16), (-1, 16), (0, 16), (1, 16), (2, 17), (3, 18)):
        flat(k, "cream", x, h, 1, 1, .25)
    for x in (-6, 4):
        flat(k, "pink", x, 18, 2, 1, .26)
