"""A round-windowed cherry red front door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("red", S["DOOR"], -.2, 0, 1.2, .1, 1.8)
    k.disc("lamp", S["DOOR"], -.26, 1.3, .26, .05)
