"""The testing chair, seen from its side, with its two-lens looker on a stalk."""


def draw(k):
    y = -1.55
    k.box("metal", 4.4, y, 0, .9, .6, .16)
    k.box("metal", 4.4, y + .2, .1, .26, .25, .5)
    k.box("red", 4.32, y, .55, .9, .6, .32)                   # the seat
    k.leaning("red", 4.64, .65, 4.8, 1.7, y, .32, .6)         # its back
    k.leaning("metal", 4.0, .65, 3.95, .2, y, .16, .3)        # and footrest
    k.box("metal", 4.88, y + .5, 0, .14, .12, 2.25)
    k.box("metal", 4.55, y + .5, 2.1, .8, .12, .14)
    for x in (4.1, 4.62):
        k.disc("metal", x, y + .35, 1.95, .28, .1)
        k.disc("black", x, y + .31, 1.95, .14, .04)
