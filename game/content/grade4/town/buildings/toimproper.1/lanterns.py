"""A pair of red paper lanterns beside the door."""


def draw(k):
    for x in (-1.15, 1.15):
        k.ball("red", x, -.45, 1.3, .4, 1.25)
        for z in (.75, 1.72):
            k.cyl("black", x, -.45, z, .24, .14)
