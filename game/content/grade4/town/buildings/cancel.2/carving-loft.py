"""A tall loft behind the middle dolls, under a teal pointed roof."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    top = doll["TOP"]
    k.box("cream", 0, 1.6, top, 2.5, 1.2, 3.4)
    for s in (-1, 1):
        k.box("wood", s * 1.2, 1.54, top, .2, .1, 3.4)
    k.gable("teal", 0, 1.3, top + 3.4, 2.72, 1.6, 1.8)
    k.box("cream", 0, 1.24, top + 3.3, 2.72, .1, .2)
    k.disc("yellow", 0, 1.2, top + 4.1, .46, .1)
    k.disc("window", 0, 1.16, top + 4.1, .32, .1)
