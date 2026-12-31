"""Two fluffy clouds beside the door."""


def draw(k):
    for side in (-1, 1):
        for x, z, r in ((1.05, .3, .38), (.82, .2, .27), (1.3, .2, .24)):
            k.ball("white", side * x, -.45, z, r)
