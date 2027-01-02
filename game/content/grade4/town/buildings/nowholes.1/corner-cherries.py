"""A great swirl of cream with a cherry on each front corner of the roof."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        x, z = s * 3.38, B["H"] + .34
        k.cone("white", x, .55, z - .15, .46, .14, .95)
        k.ball("red", x, .5, z + 1.0, .34)
