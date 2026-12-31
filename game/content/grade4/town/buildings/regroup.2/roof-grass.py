"""Grass on the middle roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("green", 0, .2, B["H"] + .35, 2 * B["W"] - 1.15, 2.45, .12)
