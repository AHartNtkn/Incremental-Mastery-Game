"""The wooden front is painted plum."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    Z = B["Z"]
    k.box("purple", 0, -.03, 0, 7.6, .03, Z - .2, no_shadow=True)
