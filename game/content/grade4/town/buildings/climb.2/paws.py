"""Two clawed paws by the door."""


def draw(k):
    for x in (-1.9, 2.55):
        k.box("greenblock", x, -.85, 0, 1.4, .85, .65)
        k.box("lightleaf", x, -.85, .65, 1.4, .85, .08)
        for d in (-.45, 0, .45):
            k.ball("white", x + d, -.9, .2, .21)
