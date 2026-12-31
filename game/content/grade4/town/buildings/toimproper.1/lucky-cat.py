"""A lucky cat waving people in."""


def draw(k):
    x, y = 3.3, -1.1
    k.ball("white", x, y, .5, .62)
    k.ball("white", x, y - .1, 1.3, .52)
    for dx in (-.28, .28):
        k.cone("white", x + dx * 1.15, y - .1, 1.6, .22, 0, .42)
    for dx in (-.18, .18):
        k.ball("black", x + dx, y - .58, 1.38, .1)
    k.ball("red", x, y - .56, .9, .18)
    k.ball("yellow", x, y - .66, .52, .22)
    k.cyl("white", x - .6, y - .15, .6, .19, .9)
    k.ball("white", x - .6, y - .15, 1.55, .25)
