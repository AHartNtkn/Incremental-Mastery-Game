"""The 4 and the 6, thick with daisies."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for shape in (B["FOUR"], B["SIX"]):
        B["stroke"](k, "white", shape, "yellow", y=-.0506, size=.19, every=1.15)
