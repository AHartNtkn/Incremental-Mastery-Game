"""Grand red double doors with little windows and brass handles."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("cream", 0, -.12, 0, 1.7, .1, 2.0)
    for x in (-.37, .37):
        k.box("red", x, -.22, 0, .7, .1, 1.82)
        k.box("window", x, -.26, 1.15, .36, .06, .42)
    for x in (-.14, .14):
        k.box("yellow", x, -.28, .65, .16, .06, .24)
