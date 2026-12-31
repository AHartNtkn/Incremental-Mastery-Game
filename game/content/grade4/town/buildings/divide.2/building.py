"""The crayon works: a cardboard box big enough to hold twelve, standing in it."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    W, H, FRONT = p["W"], p["H"], p["FRONT"]
    k.box("navy", 0, .25, 0, W - .3, 2.8, H - 2.0)
    for s in (-1, 1):
        k.box("card", s * (W / 2 - .12), 0, 0, .24, 3.2, H - 1.9)
    k.box("card", 0, 3.0, 0, W, .2, H - 1.9)
    p["standing"](k, range(12), p["STUB"])
    k.box("card", 0, 0, 0, W, .25, FRONT)
    for x0, x1, up in p["NOTCH"]:
        for s in (-1, 1):
            k.box("card", s * (x0 + x1) / 2, 0, FRONT, x1 - x0, .25, up)
    # tape where the box is folded and stuck
    k.box("tape", 0, -.03, 0, W, .05, .55)
    for s in (-1, 1):
        k.box("tape", s * 2.72, -.03, H - .5, 1.55, .05, .48)
        k.box("tape", s * 2.35, -.03, 2.75, 1.7, .05, .7)
    # a label waiting for its number
    k.sign(None, 0, 0, 2.15, 2.5, 1.4)
    k.door(0, -.05)
    k.windows((-2.35, 2.35), 0, 1.25, .7, .9)
