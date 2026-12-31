"""Jugs filled to different marks."""


def draw(k):
    for x, y, r, h, fill in ((-2.1, 1.6, 1, 2.6, 1.7), (.4, 2.2, .85, 2.2, .8), (2.4, 1.4, .7, 1.6, 1.1)):
        k.cyl("glass", x, y, 0, r, h)
        k.cyl("water", x, y, .02, r + .04, fill)
        k.cyl("white", x, y, h, r + .1, .16)
        for i in range(1, int(h / .5)):
            k.box("black", x - r * .3, y - r - .06, i * .5, .4, .08, .08)
    k.bush(-3.5, .5)
