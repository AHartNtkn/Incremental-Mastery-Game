"""A tall lamp at each end of the wheel."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        k.lamp(s * 4.55, 1.5)
