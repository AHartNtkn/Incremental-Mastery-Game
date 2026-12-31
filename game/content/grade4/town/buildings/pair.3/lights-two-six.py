"""2 and 6 light up."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for side, n in ((-1, 2), (1, 6)):
        k.box("navy", side * 3.5, -.21, 3 / 7, 1.6, .05, 16 / 7)
        B["dots"](k, "yellow", n, side * 3.5, -.24, colour="#ffff66")
