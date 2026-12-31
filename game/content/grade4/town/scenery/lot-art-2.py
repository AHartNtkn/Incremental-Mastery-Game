"""An easel with a sunny picture on it."""


def draw(k):
    for side in (-1, 1):
        k.leaning("lightwood", side * 1.7, 0, side * .5, 4.7, 1.4, .22, .2)
    k.box("lightwood", 0, 1.1, 1.2, 3.8, .5, .2)
    k.box("white", 0, 1.2, 1.4, 3.3, .14, 2.7)
    k.box("bluechalk", 0, 1.14, 2.3, 2.9, .08, 1.6)
    k.box("lightleaf", 0, 1.12, 1.6, 2.9, .08, .8)
    k.disc("yellow", .75, 1.08, 3.2, .42, .08)
    k.tree(-2.8, 3.2, kind="tall", size=.8)
    k.bush(2.7, 1)
