"""The oven's striped chimney, on the back corner of the roof, puffing sweet-smelling steam."""


def draw(k):
    k.box("terracotta", 3.22, 3.1, 3.31, .6, .55, 1.3)
    k.box("white", 3.22, 3.02, 4.45, .74, .7, .3)
    for x, z, r in ((3.22, 5.05, .27), (3.45, 5.45, .32)):
        k.ball("white", x, 3.35, z, r, no_shadow=True)
