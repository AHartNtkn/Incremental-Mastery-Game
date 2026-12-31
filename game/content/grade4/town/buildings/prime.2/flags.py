"""A tall red flag standing at each end of the house."""


def draw(k):
    for s in (-1, 1):
        k.cyl("yellow", s * 4.02, 1.9, 0, .07, 7.8)
        k.box("red", s * 4.42, 1.9, 5.5, .68, .1, 2.1)
        for z in (5.5, 6.9):   # its swallow tail
            k.box("red", s * 4.86, 1.9, z, .22, .1, .7)
        k.disc("yellow", s * 4.45, 1.84, 6.55, .24, .06)
        k.ball("yellow", s * 4.02, 1.9, 7.95, .2)
