"""A lawn for the targets to stand on."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box("grass", -1.05, -.02, 3.2, 4.45, 1.55, .08)
