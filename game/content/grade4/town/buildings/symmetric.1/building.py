"""Is the fold a line of symmetry: a butterfly house, smiling over its door, its two new wings still blank white paper: whatever
goes on one of them goes on the other, as far from the fold."""
import math
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))
HEAD = (.3, 4.7, 1.4)    # how far back, how high, how big


def face(k):
    """Painted on the head a pixel at a time, each lying just on it, so that no outline muddies the eyes and cheeks."""
    cy, cz, r = HEAD
    top = cz + cy + .3       # height on the picture (z + y) of the eyes' top

    def dot(mat, col, row, layer=0, **kw):
        x, h = (col + .5) * .1, top - (row + .5) * .1414
        a = h - cz - cy      # the ray to this pixel: z - cz = a - (y - cy)
        q = 2 * (r * r - x * x) - a * a
        if q < 0:
            return
        y = cy + (a - math.sqrt(q)) / 2   # where it meets the head
        k.box(mat, x, y - .12 - .02 * layer, h - y + .065 + .02 * layer, .1, .05, .11, no_shadow=True, **kw)

    def patch(mat, rows, col, row, **kw):
        """`rows` of '#' marks, its left edge `col` pixels right of the crease; and its fold."""
        for j, line in enumerate(rows):
            for i, c in enumerate(line):
                if c == "#":
                    dot(mat, col + i, row + j, **kw)
                    dot(mat, -1 - col - i, row + j, **kw)

    patch("white", (".###.", "#####", "#####", "#####", "#####", "#####", ".###."), 2, -1, colour="#ffffff")
    patch("black", (".##.", "####", "####", "####", ".##."), 2, 0, layer=1)
    patch("white", ("##", "##"), 3, 1, layer=2, colour="#ffffff")
    patch("pink", (".###.", "#####", ".###."), 6, 6, colour="#ffb4ac")
    patch("black", ("....##", "#####.", "###..."), 0, 7, colour="#0d021e")


def head(k):
    cy, cz, r = HEAD
    k.ball("yellow", 0, cy, cz, r)
    face(k)
    for deg in (64, 84):     # the crease over its forehead
        a = math.radians(deg)
        for d in (-4, 0, 4):
            b = a + math.radians(d)
            k.ball("purple", 0, cy - (r - .01) * math.cos(b), cz + (r - .01) * math.sin(b), .1, no_shadow=True)
    for side in (-1, 1):
        for i in range(24):
            t = i / 23
            k.ball("purple", side * (.45 + .7 * t * t), .55 + .3 * t, cz + .9 + 2.1 * t - .3 * t * t, .12, no_shadow=True)
        k.ball("pink", side * 1.22, .85, cz + 2.75, .4, no_shadow=True)
        k.ball("white", side * 1.22 - .12, .5, cz + 2.9, .11, no_shadow=True)


def draw(k):
    for side in (-1, 1):
        for edge, inside, t in ((W["LOWER_EDGE"], W["LOWER"], 0), (W["UPPER_EDGE"], W["UPPER"], .02)):
            W["cut"](k, "purple", edge, -.3, t, side)
            W["cut"](k, "white", inside, 0, .06 + t, side)
    W["cut"](k, "purple", [(-.28, .9), (.28, .9), (-.28, 4.9), (.28, 4.9)], -.25, .09)
    # body: the house
    k.cyl("cream", 0, .9, 0, 1.35, .2)
    k.cyl("yellow", 0, .9, 0, 1.2, 3.7)
    k.door(y=-.35, step=False)
    k.on_ground(lambda: k.box("tape", 0, -.85, 0, 1.7, .5, .06))
    head(k)
