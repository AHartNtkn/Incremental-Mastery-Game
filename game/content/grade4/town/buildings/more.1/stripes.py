"""Cream stripes along the front, and a little lamp at each side of the door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["stripes"](k, 0, 5.6)
    for x in (-.98, .98):
        k.box("black", x, -.25, 1.95, .34, .25, .14)
        k.ball("lamp", x, -.3, 1.68, .25, 1.15)
