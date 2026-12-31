"""The van painted fire-engine red."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["van"](k, "red", .02)
