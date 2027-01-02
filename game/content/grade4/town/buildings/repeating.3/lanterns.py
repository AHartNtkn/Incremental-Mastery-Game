"""A lantern at each end of the walk."""


def draw(k):
    for x in (-5.65, 5.65):
        k.cyl("black", x, -1.68, 0, .24, .2)
        k.cyl("black", x, -1.68, 0, .12, 1.35)
        k.ball("lamp", x, -1.68, 1.6, .32)
        k.cone("red", x, -1.68, 1.87, .32, .05, .3)
