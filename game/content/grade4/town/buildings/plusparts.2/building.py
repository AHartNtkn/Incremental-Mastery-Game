"""Add with different bottoms: a plank ice-lolly house. Half a strawberry lolly and a third of a lime one make the five sixths
in the middle lolly; the rest of each is clear ice. Its upgrades paint it frosty and give it igloos."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def lolly(k, x, bands):
    """A whole lolly on its stick: bands is [(colour, sixths)] from the foot, one for each part of its own bottom."""
    y, z, w, r = 1.0, S["H"] + .3, S["W_ICE"], S["R"]
    foot = z + S["STICK"]
    k.box("tape", x, y + .15, z, .56, .3, S["STICK"] + .3, colour="#f9cc69")
    at, foot_r = foot, .3
    for i, (colour, n) in enumerate(bands):
        low, high = at, at + n * S["SIXTH"]
        a, b = low, high
        if i == 0:                         # the soft corners at the foot
            k.box("white", x, y, low, w - 2 * foot_r, .6, foot_r, colour=colour)
            for side in (-1, 1):
                k.disc("white", x + side * (w / 2 - foot_r), y, low + foot_r, foot_r, .6, colour=colour)
            a = low + foot_r
        if high > S["TOP"] - .01:          # the round top
            b = high - r
            k.disc("white", x, y, b, r, .6, colour=colour)
        k.box("white", x, y, a, w, .6, b - a, colour=colour)
        if i:
            thick = .17 if len(bands) > 4 else .15
            k.box("white", x, y - .06, low - thick / 2, w, .08, thick, colour=S["LINE"], no_shadow=True)
        at = high
    # the shine on wet ice
    for z0, h in ((foot + .35, .9), (S["TOP"] - 1.2, .45)):
        k.box("white", x - w / 2 + .3, y - .08, z0, .18, .04, h, colour="#ffffff", no_shadow=True)


def draw(k):
    W, D, H = S["W"], S["D"], S["H"]
    k.box("lightwood", 0, 0, 0, W, D, H)
    k.box("wood", 0, -.05, 0, W, .08, .5)
    k.box("wood", 0, 0, H, W, D, .3)
    k.door(0, 0, 0)
    for x in (-1.8, 1.8):
        k.window(x, 0, .68, .8, .7)
    A, B, C = S["STRAW"], S["LIME"], S["ICE"]
    lolly(k, -1.98, [(A, 3), (C, 3)])
    lolly(k, 0, [(A, 1), (A, 1), (A, 1), (B, 1), (B, 1), (C, 1)])
    lolly(k, 1.98, [(B, 2), (C, 2), (C, 2)])
