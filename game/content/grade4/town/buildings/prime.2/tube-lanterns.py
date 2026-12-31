"""Glow Tube Lights: little test tubes of coloured light strung along the eaves, three on each side."""

LIFE = dict(does="admire", at=(0, -1.1, 0), face="back")


def draw(k):
    for side in (-1, 1):
        k.rope(side * 1.35, 2.86, side * 2.75, 2.86, -.3, "black", sag=.06, r=.07)
        for x, mat in zip((1.48, 2.06, 2.64), ("pink", "lamp", "lightleaf")):
            a = side * x
            k.box("black", a, -.42, 2.62, .22, .12, .22, no_shadow=True)
            k.cyl(mat, a, -.36, 2.14, .2, .5, no_shadow=True)
            k.ball(mat, a, -.36, 2.14, .2, no_shadow=True)
