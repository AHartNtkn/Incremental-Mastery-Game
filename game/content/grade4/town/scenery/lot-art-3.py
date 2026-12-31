"""Crayons standing in a clump, one fallen."""


def draw(k):
    for x, y, h, m in ((-2.2, 2, 3.2, "red"), (-1.1, 2.7, 4, "orange"), (.1, 2.2, 3.5, "teal"), (1.2, 2.8, 4.2, "purple"), (-.6, 1.2, 2.4, "yellow")):
        k.cyl(m, x, y, 0, .5, h)
        k.cyl("black", x, y, h * .25, .52, .12)
        k.cyl("black", x, y, h * .7, .52, .12)
        k.cone(m, x, y, h, .4, .14, .7)
    k.rod("green", 2, .7, .5, .5, 2.4)
    k.rod("green", 3.4, .7, .5, .3, .5)
