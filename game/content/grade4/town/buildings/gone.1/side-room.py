"""A low room built on the left side, under its own red roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box(B["WALL"], -4.02, 0, 0, 1.64, 1.1, 2.3)
    k.leaning(B["ROOF"], -4.8, 2.45, -3.2, 2.85, -.2, .3, 1.3)
    k.box("cream", -3.24, -.06, 0, .14, .1, 2.3)
    k.window(-4.05, 0, .45, 1.1, 1.45)
