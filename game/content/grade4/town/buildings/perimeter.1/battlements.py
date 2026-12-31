"""A stone parapet along the wall's top with one great square tooth over each window."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
STONE = "#ffeea2"


def draw(k):
    H = B["H"]
    for s in (-1, 1):
        k.box("cream", s * 2.9, -.2, H - .42, 2.9, .24, .24, colour=STONE)
        for x in (2.1, 3.65):
            k.box("cream", s * x, -.2, H - .18, .76, .24, .6, colour=STONE)
