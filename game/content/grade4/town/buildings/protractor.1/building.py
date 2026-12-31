"""Read an angle on a protractor: a swing boat whose two arms cross a protractor's marked rim, 60 degrees apart. On the first
day it is a bare ticket booth, two poles, a paper-white protractor and a plain wooden boat."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    CZ, at = W["CZ"], W["at"]
    k.box("cream", 0, 0, 0, 6.0, .55, 2.2, colour="#ffffc0")
    k.box("lightwood", 0, -.08, 2.2, 6.1, .7, .2)
    k.door(0, 0)
    for x in (-1.95, 1.95):
        k.window(x, 0, .6, .9, 1.0)
    for x in (-3.45, 3.45):                                     # the two poles that carry it
        k.box("wood", x, .1, 0, .4, .4, 7.2)
    W["rim"](k, -.05, "#ffffff", "#ffffff")
    k.box("lightwood", 0, -.1, CZ, 7.3, .4, .4)                # its straight edge, the beam
    for t in (W["T1"], W["T2"]):
        x, z = at(W["L"], t)
        k.leaning("navy", 0, CZ, x, z, -.35, .24, .15, no_shadow=True)
    W["boat"](k, "wood", False)
    k.disc("brass", 0, -.42, CZ, .38, .1)
