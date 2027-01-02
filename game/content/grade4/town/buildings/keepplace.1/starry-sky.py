"""A tall night sky behind the top bunk, with the moon, stars and two big Z's."""


def zed(k, x, z, w, h, t):
    k.box("chalk", x, 2.18, z, w, .05, t, no_shadow=True)
    k.box("chalk", x, 2.18, z + h - t, w, .05, t, no_shadow=True)
    k.leaning("chalk", x - w / 2 + t * .7, z + t / 2, x + w / 2 - t * .7, z + h - t / 2, 2.18, t, .05, no_shadow=True)


def draw(k):
    k.box("navy", 0, 2.25, 3.95, 5.6, .3, 3.0)
    k.disc("navy", 0, 2.25, 5.7, 2.2, .3)
    k.disc("yellow", 1.4, 2.2, 6.75, .55, .04)
    k.disc("navy", 1.72, 2.16, 6.95, .48, .04)
    zed(k, -1.3, 6.15, .9, 1.05, .22)
    zed(k, -.3, 6.95, .55, .65, .15)
    for x, z in ((-2.4, 6.0), (.35, 6.25), (2.4, 5.9)):
        k.box("yellow", x, 2.2, z, .14, .04, .42, no_shadow=True)
        k.box("yellow", x, 2.2, z + .13, .4, .04, .16, no_shadow=True)
