"""A palette on a stand, its brush laid across."""


def draw(k):
    k.leaning("lightwood", -1.6, 0, 0, 3.4, 1.9, .2, .2)
    k.leaning("lightwood", 1.6, 0, 0, 3.4, 1.9, .2, .2)
    k.disc("lightwood", 0, 1.4, 2.6, 1.9, .3)
    k.disc("darkwood", .9, 1.34, 1.9, .35, .1)
    for x, z, m in ((-1.1, 2.9, "red"), (-.5, 3.7, "orange"), (.4, 3.8, "yellow"), (1.1, 3.2, "green"), (-1, 1.9, "blue"), (-.2, 1.5, "purple")):
        k.disc(m, x, 1.3, z, .32, .14)
    k.leaning("teal", -2.6, .6, -.2, 2.9, 1, .22, .22)
    k.bush(3, .9, r=.5)
    k.bush(-3.4, 2, r=.45, mat="lightleaf")
