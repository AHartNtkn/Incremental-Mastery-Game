"""A band of teal tiles with white diamonds along the foot of the front."""


def draw(k):
    for s in (-1, 1):
        k.box("teal", s * 1.44, -.05, 0, 1.28, .05, .55)
        for i in range(3):
            k.box("white", s * (1.04 + .46 * i), -.09, .16, .22, .04, .24)
