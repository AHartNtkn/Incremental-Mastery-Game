"""The green roof over station 30."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


S = runpy.run_path(str(Path(__file__).with_name("shelter.py")))


def draw(k):
    S["shelter"](k, B, -1, "greenblock")
