"""The two little pots by the front grow into towers."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (-B["CORNER"], B["CORNER"]):
        B["tower"](k, x, B["FRONT"], B["H"] - .1, 1.35)
