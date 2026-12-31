"""A box of flowers under each window."""


def draw(k):
    for s in (-1, 1):
        k.box("red", s * 2.0, -.45, .2, 1.36, .35, .4)
        for i, x in enumerate((-.42, 0, .42)):
            k.ball("lightleaf", s * 2.0 + x, -.25, .66, .26)
            k.ball("yellow" if i == 1 else "pink", s * 2.0 + x, -.42, .84, .2)
