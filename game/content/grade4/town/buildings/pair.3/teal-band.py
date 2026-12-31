"""The first band painted, with a shine along its top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["arch"](k, "teal", 1.25, 1.95, y=-.17, d=.49)
    B["arch"](k, "teal", 1.95, 2.35, y=-.17, d=.49, colour="#6fd0c4")
