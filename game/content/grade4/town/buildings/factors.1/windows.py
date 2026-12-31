"""Tall lamp-lit windows."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    for x in m["WINDOWS"]:
        k.box("cream", x, -.1, .35, .9, .08, 1.5, no_shadow=True)
        k.box("lamp", x, -.14, .5, .7, .06, 1.2, no_shadow=True, colour="#ffec4a")
        k.box("cream", x, -.16, .5, .1, .06, 1.2, no_shadow=True)
        k.box("cream", x, -.16, 1.1, .7, .06, .14, no_shadow=True)
