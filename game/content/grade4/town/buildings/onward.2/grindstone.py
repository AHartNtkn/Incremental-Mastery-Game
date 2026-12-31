"""The wheel that grinds a new key, on its stand."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x in (-3.65, -2.55):
        k.box("red", x, -1.85, 0, .26, .3, .68)
    k.disc("metal", -3.1, -1.9, .72, .66, .24)
    k.disc("cream", -3.1, -1.93, .72, .46, .05)
    k.disc("red", -3.1, -1.96, .72, .18, .05)
