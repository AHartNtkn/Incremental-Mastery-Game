"""Thick fleece cuffs, turned down over the top of each boot."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x0 in b["BOOTS"]:
        x, z = x0 + .55, b["TOP"] + 2.7
        k.box("tape", x, b["Y"] - .08, z + .1, 1.14, b["D"] + .1, .3, no_shadow=True)
        for dx in (-.45, -.15, .15, .45):
            k.ball("tape", x + dx, b["Y"] + .04, z + .36, .2, no_shadow=True)
            k.ball("cream", x + dx, b["Y"] + .5, z + .36, .2, no_shadow=True)
        k.box("black", x, b["Y"] + .18, z + .57, .72, .36, .02, no_shadow=True)
