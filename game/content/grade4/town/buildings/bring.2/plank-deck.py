"""Warm planks laid between the tubs."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        k.box("cream", s * 2.23, -2.0, 0, 2.4, 1.78, .04)
        k.box("lightwood", s * 2.23, -1.9, .04, 2.2, 1.6, .02)
