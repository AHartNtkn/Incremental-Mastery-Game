"""A red banner with a gold mark near the end of each wing's wall."""


def draw(k):
    for s in (-1, 1):
        x = s * 3.47
        k.box("red", x, .3, .22, .58, .1, 1.34)
        for side in (-.19, .19):   # its swallow tail
            k.box("red", x + side, .3, 0, .2, .1, .24)
        k.box("yellow", x, .24, .84, .26, .06, .46)
        k.box("yellow", x, .24, 1.42, .6, .06, .14)
