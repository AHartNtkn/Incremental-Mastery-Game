"""The toadstool nursery on its first day: a plain two-floor wooden grow-box house with toadstools of 1, 2 and 3 spots, each taller than the last, and a tiny button just sprouting where the next will be."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    B = P["BASE"]
    k.box("lightwood", -.05, 0, 0, 9.7, 2.6, B)
    k.box("cream", -.05, -.06, B - .28, 9.9, 2.72, .3)
    k.box("soil", -.05, .15, B, 9.4, 2.3, .1)
    k.box("cream", 1.8, .15, B, .16, 2.3, .22)
    k.door(0, 0, 0)
    for x in (-1.9, 1.9):
        k.window(x, 0, .65, .9, .9)
    for x in (-3.8, -1.9, 1.9, 3.8):
        k.window(x, 0, 2.05, .7, .55)
    for i in range(3):
        P["toadstool"](k, i, range(i + 1))
    # the next one, hardly out of the soil
    k.cyl("cream", P["XS"][3], P["CY"], B, .3, .45)
    k.ball("red", P["XS"][3], P["CY"], B + .65, .52, .75)
