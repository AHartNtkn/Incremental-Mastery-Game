"""A wing for reading: the eye chart, one big E and three small ones."""


def draw(k):
    x = -2.9
    k.box("greenblock", x, 0, 0, 1.6, .8, 2.35)
    k.box("cream", x - .04, -.08, 2.25, 1.68, .92, .18)
    k.box("darkwood", x, -.05, .2, 1.46, .08, 1.95)
    k.box("white", x, -.1, .3, 1.28, .08, 1.75)
    k.box("black", x - .32, -.14, .88, .22, .06, 1.02)
    for j in (0, .4, .8):
        k.box("black", x + .02, -.14, .88 + j, .66, .06, .22)
    for a in (-.36, 0, .36):
        k.box("black", x + a, -.14, .46, .18, .06, .2)
