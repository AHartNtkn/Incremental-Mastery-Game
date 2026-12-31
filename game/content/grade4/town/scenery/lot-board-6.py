"""Old slates leaning in a ring, their sums long since worn away."""


def draw(k):
    for x, y, w, h, a in ((-2.6, 1.6, 1.5, 2.2, .3), (-.9, 3, 1.7, 2.7, .1), (1.1, 3, 1.5, 2.4, -.1), (2.7, 1.7, 1.6, 2, -.3)):
        k.turned("lightwood", x, y, 0, w + .3, .34, h + .2, a)
        k.turned("board", x - .06 * a, y - .12, .15, w, .3, h - .1, a)
    k.cyl("chalk", 0, 1.3, 0, .8, .4)
    k.bush(-3.4, .4, r=.4)
