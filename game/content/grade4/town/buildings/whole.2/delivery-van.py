"""The van that takes the parcels on into town."""


def draw(k):
    y = -1.82
    k.box("yellow", 2.65, y, .2, 1.45, .7, .85)
    k.box("yellow", 3.6, y, .2, .55, .7, .6)
    k.box("window", 3.6, y - .05, .48, .38, .06, .28)
    k.box("red", 2.65, y - .05, .45, 1.45, .06, .18)
    for x in (2.3, 3.5):
        k.disc("black", x, y - .1, .28, .28, .12)
        k.disc("metal", x, y - .14, .28, .12, .06)
