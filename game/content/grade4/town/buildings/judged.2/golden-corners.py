"""Golden corners, and a golden skirting along the foot."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W, H = s["W"], s["H"]
    for side in (-1, 1):
        s["gold"](k, side * (W / 2 - .2), -.12, 0, .62, .2, H - .4)
        for x0, x1 in ((.85, W / 2 - .5),):
            s["gold"](k, side * (x0 + x1) / 2, -.12, 0, x1 - x0, .2, .35)
