"""A red railing round the sides and back of the roof."""


def draw(k):
    for s in (-1, 1):
        k.box("red", s * 1.89, 3.42, 7.5, 1.1, .18, .24)
        for i in range(3):
            k.box("red", s * (1.5 + .36 * i), 3.45, 6.79, .14, .12, .75)
        k.box("red", s * 2.39, 1.6, 7.5, .16, 2.0, .2)
        for y in (1.6, 2.2, 2.8, 3.45):
            k.box("red", s * 2.39, y, 6.79, .16, .14, .75)
            k.ball("cream", s * 2.39, y + .06, 7.84, .15, no_shadow=True)
