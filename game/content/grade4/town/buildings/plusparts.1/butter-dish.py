"""A giant butter dish, with the knife stuck in the butter."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    x = 3.38
    k.cyl("blue", x, -1.3, 0, .6, .3)
    k.box("cheese", x - .06, -1.62, .3, .82, .62, .68)
    k.leaning("metal", x, .9, x + .3, 1.35, -1.4, .24, .1)
    k.leaning("red", x + .28, 1.3, x + .46, 1.68, -1.42, .3, .14)
