"""Jars of pond water, each with something growing."""


def draw(k):
    k.box("lightwood", 0, 1, 0, 6.6, 2.4, .8)
    for i, (mat, fill) in enumerate((("green", .8), ("blue", 1.2), ("lightleaf", 1))):
        x = -2.1 + i * 2.1
        k.cyl("glass", x, 2.1, .8, .8, 1.9)
        k.cyl(mat, x, 2.1, .82, .84, fill)
        k.cyl("lightwood", x, 2.1, 2.7, .62, .35)
    k.bush(-3.6, .5, mat="lightleaf")
    k.bush(3.6, .5)
