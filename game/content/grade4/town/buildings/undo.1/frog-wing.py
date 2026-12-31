"""A wing with a goggle-eyed frog in its window, waiting to be won."""


def draw(k):
    x = 1 * 3.34
    k.box("red", x, .2, 0, 1.28, .8, 4.5)
    k.box("chalk", x, .1, 4.5, 1.3, .9, .2)
    k.gable("yellow", x, .2, 4.7, 1.3, .8, .9)
    k.box("cream", x, .12, 1.05, 1.08, .1, 3.05)
    k.box("board", x, .06, 0.92, .92, .1, 2.81)
    k.ball("green", x, -.1, 2.22, .46, 1.0)
    k.ball("lightleaf", x, -.46, 2.18, .28)
    for s in (-1, 1):
        k.ball("green", x + s * .34, -.45, 1.83, .2)
    k.ball("green", x, -.15, 3.05, .48, .85)
    for s in (-1, 1):
        k.ball("green", x + s * .27, -.2, 3.50, .24)
        k.ball("white", x + s * .27, -.4, 3.52, .17)
        k.box("black", x + s * .27, -.6, 3.46, .1, .04, .14)
    k.box("black", x, -.68, 2.90, .5, .04, .1)
    k.box("cream", x, -.3, 1.50, 1.14, .4, .18)
