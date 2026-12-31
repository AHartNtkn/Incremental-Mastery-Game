"""A curved tiled roof on two red posts over the serving end."""


def draw(k):
    for x in (.9, 3.88):
        k.box("red", x, 3.0, 3.85, .2, .2, 1.8)
    k.box("red", 2.37, 2.95, 5.6, 3.2, .3, .25)
    for mat, w, z, h in (("navy", 3.0, 5.85, .3), ("blue", 2.4, 6.15, .3), ("navy", 1.9, 6.45, .3), ("blue", 1.5, 6.75, .3)):
        k.box(mat, 2.35, 2.75, z, w, .7, h)
    k.box("cream", 2.35, 2.8, 7.05, 1.7, .4, .18)
    for x in (1.45, 3.25):
        k.ball("brass", x, 2.95, 7.35, .2)
    for x, d in ((1.13, -1), (3.56, 1)):
        k.leaning("navy", x - .2 * d, 6.0, x + .28 * d, 6.65, 2.7, .3, .5)
