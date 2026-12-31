"""A round chrome end on the toaster, with its own great pop-up lever."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
H, D, W, SLOTS, RED, BLUE, CRUMB = (B[n] for n in ("H", "D", "W", "SLOTS", "RED", "BLUE", "CRUMB"))


def draw(k):
    s = 1
    k.box("metal", s * 3.35, 0, .35, .5, D, H - .75)
    k.disc("metal", s * 3.2, 0, H - .4, .4, D)
    k.box("black", s * 3.35, -.08, 1.0, .2, .08, 1.7)
    k.box("red", s * 3.48, -.42, 1.85, .84, .36, .62, colour=BLUE)
