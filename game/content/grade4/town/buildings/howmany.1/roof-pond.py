"""The roof filled into a wide blue pond with lily pads, and Rosie, a second pink duck, who paddles in and is not counted."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))

def draw(k):
    for s in (-1, 1):
        k.box("water", s * 2.0, .42, 2.86, 2.3, 1.5, .1)
    for x in (-2.55, 2.55):
        k.cyl("lightleaf", x, 1.15, 2.96, .55, .08)
        k.ball("pink", x, 1.15, 3.2, .25)
    P["duck"](k, 1.45, "pink")
