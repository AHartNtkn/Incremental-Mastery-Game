"""The oven's striped chimney, puffing sweet-smelling steam."""


def draw(k):
    k.box("terracotta", -2.6, 4.55, 0, 1.2, .8, 6.6)
    for z in (5.4, 6.6):
        k.box("white", -2.6, 4.45, z, 1.45, 1.0, .35)
    for x, z, r in ((-2.6, 7.5, .42), (-2.0, 8.25, .56)):
        k.ball("white", x, 4.95, z, r, no_shadow=True)
