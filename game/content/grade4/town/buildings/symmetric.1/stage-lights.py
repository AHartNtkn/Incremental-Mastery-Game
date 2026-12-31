"""A row of footlight bulbs along the front on each side of the fold."""


def draw(k):
    for side in (-1, 1):
        for i in range(4):
            x = side * (.65 + .95 * i)
            k.cyl("purple", x, -1.68, 0, .3, .1)
            k.ball("yellow", x, -1.68, .34, .29, no_shadow=True)
            k.ball("white", x - .08, -1.89, .45, .09, no_shadow=True)
