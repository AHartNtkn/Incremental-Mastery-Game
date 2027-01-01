"""A tall glass jar of corn for the chick's dinner, against the left wall."""


def draw(k):
    k.cyl("metal", -4.5, .5, 0, .5, .45)
    k.cyl("wheat", -4.5, .5, .45, .46, 2.9)
    for i in range(5):
        k.ball("yellow", -4.66 + .16 * (i % 3), .06, .9 + .5 * i, .14)
    k.cyl("glass", -4.5, .5, 3.35, .46, 1.3)
    k.cyl("metal", -4.5, .5, 4.65, .5, .2)
    k.cyl("orange", -4.5, .5, 4.85, .5, .4)
    k.ball("orange", -4.5, .5, 5.45, .24)
