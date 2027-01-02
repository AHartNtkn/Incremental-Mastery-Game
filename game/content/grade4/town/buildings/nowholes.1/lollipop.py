"""A giant swirly lollipop by the left wall."""


def draw(k):
    x, y = -3.52, -.5
    k.cyl("white", x, y, 0, .12, 1.6)
    for mat, r, d in (("red", .46, 0), ("white", .33, -.04), ("red", .2, -.08), ("white", .09, -.12)):
        k.disc(mat, x, y + d, 2.05, r, .1)
