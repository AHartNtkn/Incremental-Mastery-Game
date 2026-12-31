"""Both wing halls painted purple."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    T["repaint"](k, "wall-wings", "purple")
