"""A glasshouse wing, full of green."""


def draw(k):
    x = -4.02
    k.box("cream", x, -.1, 0, 1.8, 2.3, .4)
    k.box("greenhouse", x, -.05, .4, 1.7, 2.2, 2.3)
    k.gable("greenhouse", x, -.1, 2.7, 1.8, 2.3, 1.4)
    for dx in (-.85, 0, .85):
        k.box("white", x + dx, -.14, .4, .14, .1, 2.3)
    k.box("white", x, -.16, 2.62, 1.8, .12, .18)
    k.box("white", x, -.16, 1.5, 1.8, .1, .12)
    for s in (-1, 1):
        k.leaning("white", x + s * .9, 2.75, x, 4.1, -.2, .16, .1)
    for dx in (-.42, .42):
        k.ball("leaf", x + dx, -.14, .75, .34)
        k.ball("lightleaf", x + dx, -.2, 1.1, .24)
        k.ball("red", x + dx, -.4, 1.0, .13)
