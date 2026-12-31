"""A big yellow bow tie: it has dressed up for dinner."""


def draw(k):
    for s in (-1, 1):
        for i, h in enumerate((.45, .7, .95)):
            k.box("yellow", 2.45 + s * (.2 + i * .24), .3, 4.0 - h / 2, .26, .2, h)
    k.box("orange", 2.45, .22, 3.8, .34, .2, .4)
