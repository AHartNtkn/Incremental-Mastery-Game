"""Window Boxes: a matching box of flowers under each round window."""

LIFE = dict(does="water", at=(-2.0, -.35, 0), face="back")


def draw(k):
    for side in (-1, 1):
        x = side * 2.02
        k.box("white", x, .0, .55, 1.05, .4, .36)
        for i, mat in enumerate(("red", "yellow", "red")):
            a = x + (i - 1) * .36
            k.ball("lightleaf", a, .18, .98, .2, no_shadow=True)
            k.ball(mat, a, .06, 1.14, .15, no_shadow=True)
