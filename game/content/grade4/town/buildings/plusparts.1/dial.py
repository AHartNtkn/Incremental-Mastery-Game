"""A shining chrome band along the top of the front, with the browning dial in its middle."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    for side in (-1, 1):
        k.box("white", side * 1.53, -.06, H - .42, 2.2, .06, .3)
    k.disc("black", 0, -.14, H - .3, .46, .12)
    k.disc("cream", 0, -.2, H - .3, .32, .08)
    k.box("red", 0, -.26, H - .32, .14, .06, .36)
