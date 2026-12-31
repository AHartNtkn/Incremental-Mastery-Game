"""The grand red marquee round the sum, set with bulbs."""


def draw(k):
    k.box("red", 0, .28, 6.1, 5.34, 1.5, .25)
    for s in (-1, 1):
        k.box("red", s * 2.5, .34, 6.3, .34, .5, 1.7)
    for s in (-1, 1):
        k.box("red", s * 1.96, .42, 7.85, 1.42, .5, .2)
    for x in (-2.42, -1.96, -1.5, 1.5, 1.96, 2.42):
        k.ball("lamp", x, .45, 8.05, .22, no_shadow=True)
    for x in (-2.46, 2.46):
        for z in (6.55, 7.1, 7.65):
            k.ball("lamp", x, .12, z, .22, no_shadow=True)
    for i in range(8):
        k.ball("lamp", -2.46 + 4.92 * i / 7, .12, 6.2, .2, no_shadow=True)
