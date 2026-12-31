"""Flower boxes spilling leaves and blooms under all four windows."""


def draw(k):
    for x in (-1.48, .12, 1.72, 3.32):
        k.box("terracotta", x, -.34, .12, 1.3, .3, .34)
        for i, mat in enumerate(("red", "yellow", "pink", "red")):
            k.ball("leaf", x - .39 + .26 * i, -.3, .52, .22)
            k.ball(mat, x - .39 + .26 * i, -.44, .62 + .12 * (i % 2), .2)
