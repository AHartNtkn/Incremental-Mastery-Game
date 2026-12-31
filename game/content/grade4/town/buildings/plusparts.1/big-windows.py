"""The peepholes grow into two big windows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    for side in (-1, 1):
        k.window(side * 1.95, -.14, 1.02, 1.2, .98)
