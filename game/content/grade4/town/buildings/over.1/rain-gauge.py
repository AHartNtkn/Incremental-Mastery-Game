"""Rain Gauge: a great glass measuring tube on the roof, marked up its side, with a funnel on top."""

LIFE = dict(does="read rain", at=(-4.0, .4, 4.3), face="back")


def draw(k):
    k.cyl("metal", -3.95, 2.3, 4.3, .5, .3)
    k.cyl("glass", -3.95, 2.3, 4.6, .4, 2.8)
    k.cyl("water", -3.95, 2.28, 4.6, .42, 1.5)
    for i in range(6):
        k.box("black", -3.95 + .12, 1.84, 4.9 + i * .42, .3, .04, .1, no_shadow=True)
    k.cone("metal", -3.95, 2.3, 7.4, .28, .65, .6)
    k.cyl("navy", -3.95, 2.3, 8.0, .46, .03)
