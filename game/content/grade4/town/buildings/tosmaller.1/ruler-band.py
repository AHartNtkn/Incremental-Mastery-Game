"""A ruler for a frieze, over the door and windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("ruler", 0, -.14, 2.05, 4.2, .1, .6)
