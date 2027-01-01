"""A hatchery: eggs are packed in fours, two boxes are full, and the one egg left over is cracking on its own nest."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("wood", 0, 0, 0, 8.0, 3.2, P["EAVES"])
    k.box("lightwood", 0, -.02, P["EAVES"], 8.0, 3.22, .5)
    k.box("darkwood", 0, -.15, 3.0, 8.1, 3.5, .25)
    # the door in its wooden arch
    P["arch"](k, "lightwood", -.04)
    k.door(0, -.02, mat="door", h=1.6)
    for x in P["WINDOWS"]:
        k.window(x, 0, .7, w=1.5, h=1.1)
        k.box("lightwood", x, -.1, 1.9, 1.9, .14, .14)
        for a in (-1.07, 1.07):
            k.box("lightwood", x + a, -.12, .7, .3, .1, 1.2)
    k.at(0, 0, .5)   # everything on the roof
    # two boxes of four
    for x in P["BOXES"]:
        k.box("card", x, -.05, 2.75, 2.55, 1.8, .25)
        k.box("card", x, .85, 2.75, 2.55, .5, 1.05)
        for a in (-.6, .6):
            k.ball("white", x + a, 1.3, 4.55, .55, 1.2)
            k.ball("white", x + a, .35, 3.65, .56, 1.2)
        k.box("card", x, -.2, 2.75, 2.55, .16, .65)
    # the one left over, on its own straw, beginning to crack
    k.cyl("wheat", 0, 1.3, 2.75, 1.45, .6)
    for i in range(10):
        x = -1.32 + .293 * i
        k.box("yellow" if i % 2 else "wheat", x, 1.3 - (2.1 - x * x) ** .5 - .06, 2.85 + .22 * (i % 3 == 0), .16, .12, .6)
    k.ball("white", 0, 1.25, 4.35, .88, 1.3)
    pts = [(.05, 5.4), (-.25, 5.0), (.2, 4.7), (-.15, 4.35), (.1, 4.1)]
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):   # the crack, lying on the shell
        for j in range(6):
            x, z = x0 + (x1 - x0) * j / 5, z0 + (z1 - z0) * j / 5
            k.ball("darkwood", x, 1.27 - (.88 ** 2 - x * x - ((z - 4.35) / 1.3) ** 2) ** .5, z, .09, no_shadow=True)
    # the lamp's post, with a small bulb
    k.cyl("metal", 1.2, 2.7, 2.75, .22, 6.8)
    k.leaning("metal", 1.3, 9.45, -.1, 9.7, 2.65, .3, .2)
    k.ball("lamp", 0, 2.4, 9.3, .34, no_shadow=True)
