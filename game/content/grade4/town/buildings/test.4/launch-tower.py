"""The red steel tower that holds the rocket until it goes."""


def draw(k):
    for x in (-3.22, -2.72):
        k.box("red", x, 2.8, 0, .18, .2, 7.5)
    for i in range(6):
        z = .4 + i * 1.15
        k.leaning("red", -3.2, z, -2.74, z + 1.0, 2.86, .14, .1)
        k.box("red", -2.97, 2.8, z, .6, .18, .14)
    k.box("yellow", -2.97, 2.7, 7.5, .9, .4, .3)
    k.box("red", -2.15, 2.8, 7.0, 1.55, .2, .25)
    k.ball("lamp", -2.97, 2.9, 8.1, .3)
