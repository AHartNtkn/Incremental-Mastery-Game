"""The nought in roses."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["stroke"](k, "pink", B["nought"](), "red", .75, y=-.0506, size=.22)
