"""The great tent, all sides alike, painted orange."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    T["repaint"](k, "paper-middle", "orange")
