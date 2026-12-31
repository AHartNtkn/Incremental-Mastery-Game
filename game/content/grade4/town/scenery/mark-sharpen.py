"""A pump worked by a sharpener's crank."""


def draw(k):
    k.cyl("metal", 0, .8, 0, .9, .3)
    k.cyl("red", 0, .8, .3, .5, 2.4)
    k.cone("metal", 0, .8, 2.7, .62, .1, .8)
    k.leaning("metal", .4, 1.9, 1.3, 1.6, .5, .28, .3)
    k.disc("metal", -.55, .5, 1.9, .5, .2)
    k.box("black", -1, .3, 1.8, .9, .16, .18)
    k.ball("yellow", -1.45, .3, 1.9, .26)
    k.cyl("lightwood", 1.4, .5, 0, .45, .6)
    k.cyl("water", 1.4, .5, .55, .36, .08)
