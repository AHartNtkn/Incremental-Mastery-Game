"""A tall red flag standing at each end of the house."""


def draw(k):
    for s in (-1, 1):
        k.cyl("brass", s * 4.08, 1.9, 0, .11, 5.9)
        k.box("red", s * 4.4, 1.9, 4.45, .55, .1, 1.35)
        k.box("red", s * 4.82, 1.9, 4.75, .32, .1, .75)
        k.box("yellow", s * 4.42, 1.84, 4.95, .28, .06, .35)
        k.ball("yellow", s * 4.08, 1.9, 6.05, .24)
