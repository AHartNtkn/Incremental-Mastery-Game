"""A giant jar of Strawberry jam."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    x = -3.42
    k.cyl("red", x, -1.38, 0, .52, 1.0, colour="#9e3443")
    k.box("cream", x, -1.93, .26, .56, .06, .46)
    k.box("red", x, -1.99, .38, .22, .06, .22, colour=RED)
    k.cyl("yellow", x, -1.38, 1.0, .46, .22)
