"""A gold lamp at each corner of the yard."""


def draw(k):
    for s in (-1, 1):
        x = s * 4.65
        k.cyl("black", x, -1.5, 0, .28, .2)
        k.cyl("brass", x, -1.5, 0, .14, 1.7)
        k.ball("lamp", x, -1.5, 1.85, .34)
