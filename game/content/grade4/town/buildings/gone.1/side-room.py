"""A low room built on the left side, under its own red roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box(B["WALL"], -4.02, 0, 0, 1.64, 2.4, 2.15)
    k.leaning(B["ROOF"], -4.76, 2.3, -3.2, 2.85, -.25, .42, 2.7)
    k.box("cream", -3.24, -.06, 0, .14, .1, 2.15)
    k.window(-4.1, 0, .55, .85, 1.05)
