"""The crab baths, first day: a little sandy bath house with a great crab of plain tiles on its roof; the last piece of its
right claw is still on the hoist, over the empty outline that matches the left."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    TW, TH, TOP, LIFT, POLE, left = (S[n] for n in ("TW", "TH", "TOP", "LIFT", "POLE", "left"))
    k.box("bread", 0, 0, 0, 8.0, 1.8, 2.2)
    k.box("white", 0, -.15, 2.2, 8.0, 2.0, .35)
    k.door(0, 0, 0)
    for x in S["WINDOWS"]:
        k.window(x, 0, .8, .6, .65)
    S["crab"](k, lambda r, c: True, "#f4e8cc", "#8d7165", -.05)
    # its eyes and its smile
    for c, look in ((5, .1), (7, -.1)):
        x, z = left(c) + TW / 2, TOP - 3 * TH
        k.box("white", x, -.14, z, .65, .1, TH, no_shadow=True)
        k.box("black", x + look, -.2, z + .14, .3, .1, .45, no_shadow=True)
    z = TOP - 6 * TH
    for x, dz in ((-.6, .5), (-.3, .25), (0, .25), (.3, .25), (.6, .5)):
        k.box("black", x, -.12, z + dz, .3, .1, .28, no_shadow=True)
    # the empty place, outlined
    x0, x1, z0 = left(10), left(12), TOP - TH
    for x in (x0 + .07, x1 - .07):
        k.box("black", x, -.05, z0, .12, .1, TH, no_shadow=True)
    for z in (z0, z0 + TH - .14):
        k.box("black", (x0 + x1) / 2, -.05, z, x1 - x0, .1, .14, no_shadow=True)
    # the hoist, and the rope to the last piece
    x = (x0 + x1) / 2
    hung = TOP - TH + LIFT + TH
    k.box("lightwood", POLE, .1, 0, .3, .3, hung + .35)
    k.box("lightwood", (x - .3 + POLE + .15) / 2, -.1, hung + .3, POLE + .15 - x + .3, .5, .3)
    k.box("black", x, -.05, hung, .12, .1, .35)
