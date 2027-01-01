"""Rings for the third target, where the arrows are going."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    B["rings"](k, 5)
