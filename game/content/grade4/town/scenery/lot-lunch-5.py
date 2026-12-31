"""A tower of biscuits, one with a bite out of it."""


def draw(k):
    for i in range(5):
        k.cyl("bread" if i % 2 else "crust", -1.3 + .12 * (i % 3), 1.8, i * .5, 1.35, .42)
        k.cyl("cream", -1.3, 1.8, i * .5 + .4, 1.15, .12)
    for x, y in ((-1.8, 1.2), (-.9, 1.5), (-1.3, 2.3)):
        k.cyl("chocolate", x, y, 2.5, .2, .12)
    k.disc("crust", 1.8, 1.4, 1.25, 1.25, .4)
    for x, z in ((1.4, .9), (2.2, 1.1), (1.7, 1.8)):
        k.disc("chocolate", x, 1.32, z, .2, .1)
    k.ball("bread", 3, .8, .2, .3)
    k.tree(3.2, 3.1, size=.8)
