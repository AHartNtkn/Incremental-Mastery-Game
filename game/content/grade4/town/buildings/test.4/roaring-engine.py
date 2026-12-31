"""The engine bell under the rocket, and the steam rolling over the pad."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.cone("black", 0, P["CY"], P["DECK"], 1.15, .7, P["FOOT"] - P["DECK"])
    k.cone("brass", 0, P["CY"], P["DECK"], 1.2, 1.14, .14)
    for x, y, r in ((-1.75, .75, .34), (-1.35, .5, .52), (-.6, .25, .44), (.15, .4, .55), (.85, .3, .42), (1.4, .55, .52), (1.75, .8, .33)):
        k.ball("white", x, y, P["DECK"] + r * .75, r, no_shadow=True)
