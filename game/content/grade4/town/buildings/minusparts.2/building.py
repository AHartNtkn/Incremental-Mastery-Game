"""Subtract with different bottoms: a cake bakery with one tray cake on its roof, cut four across and three back. The back
third is gone and three more pieces are out, a quarter, so five twelfths stand there. Its upgrades ice it, fill it with
jam and cream, and serve the three on a great cake server."""
import math

import numpy as np

W, D, H = 6.6, 4.5, 2.8                  # the shop
CW, RD = 1.5, 1.34                       # one twelfth of the cake
TOP = H + .34                            # where the cake stands
FRONT = .25                              # the cake's front face
XS = [(c - 1.5) * CW for c in range(4)]  # the middles of its four columns
HAVE = [(x, FRONT) for x in XS] + [(XS[0], FRONT + RD)]   # the five pieces that are there
WX, MID = 2.14, 1.25                     # the windows' middles, and half the stem's width
ICE = "#ffc0cc"
TALL = 1.1                                # how high the sponge stands


def sponge(k, x, y, z, w, d):
    k.box("bread", x, y, z, w, d, TALL)


def cuts(k, mat, pieces, z, front=0.0, colour=None, low=TOP):
    """The knife's lines through pieces that touch: a line wide, on top and down the front."""
    kw = {"colour": colour} if colour else {}
    for x, y in pieces:
        if y == FRONT and x < XS[3]:
            k.box(mat, x + CW / 2, y - front - .02, z, .13, RD + front + .02, .02, **kw)
            k.box(mat, x + CW / 2, y - front - .03, low, .13, .02, z - low, **kw)
        elif y > FRONT:
            k.box(mat, x, y - .05, z, CW, .13, .02, **kw)


def draw(k):
    k.box("purple", 0, 0, 0, 2 * MID, D, H)          # the stand's stem: the shop as it starts
    k.box("purple", 0, -.1, H - .45, W + .3, D + .2, .62)
    k.box("white", 0, .1, H + .17, W - .1, D - .2, .17)
    for x, y in HAVE:
        sponge(k, x, y, TOP, CW, RD)
    cuts(k, "crust", HAVE, TOP + TALL)
    k.door(0, 0, 0, mat="door", h=1.6)
    for x in (-.95, .95):
        k.box("cream", x, -.05, .9, .3, .06, .55)
        k.box("window", x, -.09, 1.0, .18, .06, .35)


def room(k, s):
    """One side of the shop: its wall, a shop window with red shutters, and a ledge of cupcakes."""
    k.box("purple", s * (MID + 3.0) / 2, 0, 0, 3.0 - MID, D, H - .45)
    x = s * WX
    k.window(x, 0, .98, 1.0, 1.0)
    for dx in (-.74, .74):
        k.box("red", x + dx, -.13, .88, .22, .1, 1.2)
    k.box("white", x, -.35, .32, 1.7, .34, .18)
    for dx in (-.55, 0, .55):
        k.box("brass", x + dx, -.32, .5, .38, .2, .18)
        k.ball("pink", x + dx, -.22, .78, .22)
        k.ball("red", x + dx, -.28, .97, .12)
