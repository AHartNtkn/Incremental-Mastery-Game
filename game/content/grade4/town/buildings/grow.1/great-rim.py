"""The wide rim, edged in cream, with moss over the soil."""


def draw(k):
    k.box("terracotta", 0, -.25, 3.5, 4.7, 1.0, .75)
    for z in (3.5, 4.13):
        k.box("cream", 0, -.3, z, 4.78, .1, .13)
    k.box("leaf", 0, -.12, 4.23, 4.3, .74, .06)
    for i in range(-4, 5):
        k.ball("lightleaf", i * .49, .12, 4.27, .2, .6)
