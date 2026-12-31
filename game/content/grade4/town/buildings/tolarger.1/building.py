"""The bucket house on its first day: a great tin pail to live in, and a little pail just like it on a shelf each side."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    top, high = S["TOP_W"], S["HIGH"]
    S["pail"](k, "metal", 0, 0, 0, S["LOW_W"], top, high, 1.3)
    k.box("cream", 0, -.08, high, top + .26, 1.46, .26)
    k.box("black", 0, .06, high + .22, top - .5, 1.06, .06)
    S["handle"](k, "black", 0, .65, high + .26, top / 2, 1.8, .11)
    k.door(0, 0, mat="door")
    for x in (-.7, .7):
        k.window(x, 0, 2.8, .6, .7)
    for side in (-1, 1):
        x = side * S["SIDE"]
        for post in (-.78, .78):
            k.box("lightwood", x + post, 1.0, 0, .18, .18, S["SHELF"])
        k.box("lightwood", x, .15, S["SHELF"], 1.82, 1.05, .22)
        S["little"](k, x, S["SHELF"] + .22)
