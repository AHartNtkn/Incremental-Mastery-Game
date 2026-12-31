"""Chalk-Dust Slide: from the missing room straight down to the yard."""
LIFE = dict(does="slide", at=(3.0, 1.45, 3.22), face="right")


def draw(k):
    k.box("lightwood", 3.0, .9, 3.0, .6, 1.1, .22)
    k.box("darkwood", 3.0, 1.7, 0, .22, .22, 3.0)
    k.box("darkwood", 3.7, 1.6, 0, .2, .2, 1.4)
    k.leaning("yellow", 3.15, 3.05, 4.3, .4, .95, .32, .95)
    k.leaning("red", 3.2, 3.38, 4.35, .73, .8, .24, .16)
    k.leaning("red", 3.2, 3.38, 4.35, .73, 1.85, .24, .16)
    k.box("yellow", 4.35, .95, .14, .6, .95, .28)
    for x, z, r in ((4.4, .65, .2), (4.55, .95, .14)):
        k.ball("chalk", x, .8, z, r)
