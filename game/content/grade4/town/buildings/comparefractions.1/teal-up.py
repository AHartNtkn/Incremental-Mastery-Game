"""The upstairs wall painted teal."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    left, right = B["PAINT_X"]
    k.box("teal", (left + right) / 2, 1.66, B["H1"] + .3, right - left, .04, B["H2"] - B["H1"] - .46, no_shadow=True)
