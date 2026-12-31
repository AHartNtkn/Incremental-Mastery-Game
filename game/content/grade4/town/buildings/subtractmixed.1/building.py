"""Subtract mixed numbers: a little strawberry-milk bar. One carton stands whole on its roof; another is opened and
poured into four glasses, a quarter to each."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("card", -2.425, 0, 0, 4.35, 3.2, 2.9)
    k.box("wood", -2.5, -.1, 2.85, 4.5, 3.4, .25)
    k.box("lightwood", -2.5, .05, 3.1, 4.5, 3.1, .1)
    k.door(-2.4, 0, 0, mat="door", h=1.7)
    for x in (-3.8, -1.0):
        k.window(x, 0, .5, 1.0, 1.05)
    S["carton"](k, S["FIRST"])

    # the stand that tips the third carton
    k.box("darkwood", 3.45, .05, 0, .42, .42, 4.55)
    k.leaning("darkwood", 2.95, 4.15, 4.4, 4.92, -.2, .3, .7)
    S["tipped"](k)
    for x, full in zip(S["XS"], S["FULL"]):
        S["glass"](k, x, full)
    S["pour"](k)
