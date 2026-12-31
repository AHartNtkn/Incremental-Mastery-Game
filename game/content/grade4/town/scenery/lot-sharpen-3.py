"""Pencils stacked like logs."""


def draw(k):
    for row, (n, y) in enumerate(((4, .5), (3, .95), (2, 1.4))):
        for i in range(n):
            m = ("yellow", "red", "green", "blue")[(i + row * 2) % 4]
            k.disc(m, -1.8 + i * 1.02 + row * .51, y, .5 + row * .86, .5, 2.6)
            k.disc("bread", -1.8 + i * 1.02 + row * .51, y - .06, .5 + row * .86, .4, .1)
            k.disc("black", -1.8 + i * 1.02 + row * .51, y - .12, .5 + row * .86, .16, .1)
    k.tree(3, 2.6, kind="fir", size=.95)
