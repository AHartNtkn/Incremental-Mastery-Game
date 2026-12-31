"""A roll of paper let go, with a painted path along it."""


def draw(k):
    k.rod("white", -2.2, 2.6, .9, .9, 3)
    k.rod("card", -2.2, 2.6, .9, .3, 3.3)
    k.on_ground(lambda: k.box("white", -2.2, -.2, 0, 3, 2.9, .08))
    for i, m in enumerate(("red", "yellow", "teal")):
        k.on_ground(lambda: k.box(m, -3 + i * .8, .1, 0, .4, 2, .12))
    for x, m in ((.9, "red"), (2, "blue"), (3.1, "yellow")):
        k.cyl("metal", x, 1.2, 0, .5, .8)
        k.cyl(m, x, 1.2, .78, .4, .06)
    k.tree(2.4, 3.3, size=.9)
