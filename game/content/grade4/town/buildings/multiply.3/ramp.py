"""A smooth pale rolling ramp with a cream rail."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["ramp"](k, "yellow", "cream", y=-.3006)
