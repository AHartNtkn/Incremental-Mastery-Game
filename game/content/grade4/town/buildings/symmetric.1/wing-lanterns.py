"""Paper Lanterns: a folded lantern hung from each side, at the same height."""

LIFE = dict(does="light lanterns", at=(2.9, -.1, 0), face="back")


def draw(k):
    for side in (-1, 1):
        x = side * 2.85
        k.box("black", x, .55, 3.05, .1, .1, .5, no_shadow=True)
        k.box("darkwood", x, .4, 2.95, .4, .3, .12, no_shadow=True)
        k.ball("lamp", x, .5, 2.45, .46, 1.1, no_shadow=True)
        k.box("red", x, .02, 2.38, .7, .1, .14, no_shadow=True)
        k.box("darkwood", x, .4, 1.86, .4, .3, .12, no_shadow=True)
        k.box("red", x, .45, 1.55, .12, .1, .32, no_shadow=True)
