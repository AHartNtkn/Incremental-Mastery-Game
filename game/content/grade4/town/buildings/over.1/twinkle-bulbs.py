"""Fairground bulbs running up both sides of the roof."""


def draw(k):
    for x in (-4.15, 4.15):
        for i in range(3):
            y = .8 + i * 1.15
            k.cyl("darkwood", x, y, 5.1, .26, .05, no_shadow=True)
            k.ball("lamp", x, y, 5.22, .2, no_shadow=True)
