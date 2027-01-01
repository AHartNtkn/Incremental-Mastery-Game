"""The wing with the orange slice that is already whole."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


W = runpy.run_path(str(Path(__file__).with_name("wings.py")))["wing"]


def draw(k):
    W(k, B, -1)
    for i in range(6):
        B["wedge"](k, -3.2, B["SIDE"] + .47 + B["R"], B["Y"], 60 * i, 60 * i + 60)
