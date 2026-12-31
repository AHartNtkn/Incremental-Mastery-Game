"""A pair of scales."""


def draw(k):
    k.box("darkwood", 0, 1.4, 0, 3.4, 1.8, .4)
    k.box("brass", 0, 2.1, .4, .3, .3, 3.2)
    k.box("brass", 0, 2.1, 3.5, 4.8, .24, .24)
    k.ball("brass", 0, 2.2, 3.95, .32)
    for side in (-1, 1):
        k.box("black", side * 2.2, 2.2, 1.9, .1, .1, 1.6)
        k.cone("brass", side * 2.2, 2.2, 1.5, .5, 1, .4)
        k.bush(side * 3.4, .8, mat="lightleaf" if side < 0 else "leaf")
    k.ball("red", -2.2, 2.2, 2.1, .5)
    for dx in (-.4, .3):
        k.box("blueblock", 2.2 + dx, 2, 1.85, .55, .55, .55)
