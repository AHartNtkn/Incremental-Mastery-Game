"""Rings for the two little targets."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    B["rings"](k, 2)
    B["rings"](k, 3)
