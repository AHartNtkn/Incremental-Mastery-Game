"""A wide golden rim along the top of the chest."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W, H = s["W"], s["H"]
    # it stops for the lock
    for a, b in ((-W / 2 - .12, 2.24), (3.06, W / 2 + .12)):
        s["gold"](k, (a + b) / 2, -.14, H - .4, b - a, .34, .55)
