"""Roses climbing both corners of the tower."""


def draw(k):
    for side in (-1, 1):
        x = side * 1.42
        for i in range(8):
            k.ball("lightleaf" if i % 2 else "leaf", x + .04 * (-1) ** i, -.14, .3 + .6 * i, .26)
        for i, z in enumerate((.75, 2.0, 3.2, 4.4)):
            k.ball("red" if i % 2 else "pink", x + .04 * (-1) ** i, -.45, z, .22)
