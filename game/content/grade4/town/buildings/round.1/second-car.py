"""A second car, at 32: short of halfway, so it rolls back to 30."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["car"](k, -1, "32")
