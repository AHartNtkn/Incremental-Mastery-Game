"""Heavy lids and long lashes."""


def draw(k):
    for x in (1.5, 3.0):
        k.box("lightleaf", x - .1, .12, 6.62, 1.1, .5, .25)
        k.box("black", x - .1, .08, 6.54, 1.15, .1, .14)
        k.leaning("black", x - .6, 6.64, x - .9, 7.05, .06, .16, .1)
        k.leaning("black", x + .4, 6.64, x + .65, 7.05, .06, .16, .1)
