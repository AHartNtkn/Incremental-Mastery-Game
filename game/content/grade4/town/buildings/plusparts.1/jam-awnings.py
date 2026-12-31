"""A striped awning over each window, in the colour of its jam."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    for side, jam in ((-1, "red"), (1, "blue")):
        k.awning(side * 1.95, 0, 2.82, 1.6, a=jam, b="cream", d=.38)
