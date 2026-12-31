"""A tower that is a sharpened yellow pencil."""


def draw(k):
    x, y = -3.2, .6
    k.cyl("red", x, y, 0, .75, .4)
    k.cyl("yellow", x, y, .4, .72, 5.2)
    k.cyl("red", x, y, 5.6, .75, .28)
    k.cone("bread", x, y, 5.88, .72, .2, 1.6)
    k.cone("black", x, y, 7.48, .2, 0, .48)
    for z in (1.3, 3.5):
        k.window(x, y - .72, z, .6, .9)
