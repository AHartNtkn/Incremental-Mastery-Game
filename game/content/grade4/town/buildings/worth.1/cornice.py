"""A deep cream edge all along the front of the roof, with a red line under it."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    k.box("cream", 0, -.12, B["Z"] - .05, 7.8, .3, .28)
    k.box("red", 0, -.14, B["Z"] + .23, 7.8, .3, .16)
