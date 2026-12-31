"""Candy stripes and two round lamps beside the door."""


def draw(k):
    for s in (-1, 1):
        for i, x in enumerate((.95, 1.17, 1.39, 1.59)):
            k.box("white" if i % 2 else "red", s * x, -.04, .15, .22, .04, 1.3)
        k.box("black", s * 1.3, -.2, .85, .16, .2, .16)
        k.ball("lamp", s * 1.3, -.3, 1.15, .38)
