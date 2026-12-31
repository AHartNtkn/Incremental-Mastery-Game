"""A red and white striped awning over the shop front."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.awning(0, 0, B["H"] - .12, 3.9, "red", "white", d=.4)
