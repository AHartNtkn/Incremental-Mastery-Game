"""Keep going down: a garden chime hall on its first day, a bare wooden frame over a little hut, hung with flowerpots turned
upside down in strings of 4, 3, 2 and 1."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def note(k, x, z):
    for dx in (-.6, .6):
        k.disc("yellow", x + dx - .25, -.95, z + .34, .42, .3)
        k.box("yellow", x + dx + .02, -.95, z + .34, .28, .3, 1.35)
    k.leaning("yellow", x - .6, z + 1.55, x + .75, z + 1.85, -.95, .45, .3)


def draw(k):
    k.box("cream", 0, 0, 0, 8.9, .4, 2.5)
    k.box("lightwood", 0, -.02, 2.3, 9.0, .45, .2)
    k.door(0, 0, 0)
    k.window(-2.0, 0, .6, .9, .8)
    k.window(2.0, 0, .6, .9, .8)
    W["frame"](k, "lightwood")
    note(k, 0, W["TOP"] + .45)
    for x, n in zip(W["XS"], W["COUNTS"]):
        k.box("darkwood", x, -.5, W["TOP"] - n * W["P"], .18, .1, n * W["P"], no_shadow=True)
    for x, z in W["pots"]():
        W["rim"](k, x, z, "#d57c47")
        f = W["FRONT"] + .05
        W["slope"](k, "terracotta", x, f, z + .26, 1.15, .72, .62, .3, colour="#d57c47", no_shadow=True)
        k.box("black", x, f - .06, z + .72, .22, .08, .11, no_shadow=True)
