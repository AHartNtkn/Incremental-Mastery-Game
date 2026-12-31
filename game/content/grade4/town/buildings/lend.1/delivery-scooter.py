"""Boards along the front, and the delivery scooter on them."""


def draw(k):
    k.on_ground(lambda: k.box("lightwood", 0, -2.0, 0, 7.9, 1.05, .1))
    for x in (-3.0, -1.92):
        k.disc("black", x, -1.45, .42, .4, .3)
        k.disc("metal", x, -1.5, .42, .15, .08)
    k.box("red", -2.46, -1.5, .38, .9, .4, .26)
    k.box("red", -2.9, -1.52, .62, .95, .5, .38)
    k.box("white", -2.9, -1.5, 1.0, .9, .6, .82)
    k.disc("red", -2.9, -1.56, 1.4, .25, .08)
    k.box("red", -2.05, -1.5, .45, .38, .4, 1.1)
    k.box("black", -2.05, -1.52, 1.55, .7, .3, .22)
    k.disc("lamp", -2.05, -1.56, 1.22, .14, .08)
