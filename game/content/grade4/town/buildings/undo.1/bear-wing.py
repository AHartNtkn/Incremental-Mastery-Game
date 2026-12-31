"""A wing with a great big teddy bear in its window, waiting to be won."""


def draw(k):
    x = -1 * 3.34
    k.box("red", x, .2, 0, 1.28, .8, 4.5)
    k.box("chalk", x, .1, 4.5, 1.3, .9, .2)
    k.gable("yellow", x, .2, 4.7, 1.3, .8, .9)
    k.box("cream", x, .12, 1.05, 1.08, .1, 3.05)
    k.box("board", x, .06, 0.92, .92, .1, 2.81)
    k.ball("wood", x, -.1, 2.22, .46, 1.05)                     # body
    k.ball("tape", x, -.48, 2.10, .26)
    for s in (-1, 1):
        k.ball("wood", x + s * .33, -.45, 1.83, .2)              # feet
        k.ball("wood", x + s * .36, -.1, 3.66, .2)               # ears
        k.ball("tape", x + s * .36, -.3, 3.67, .09)
    k.ball("wood", x, -.15, 3.18, .48)                           # head
    k.ball("tape", x, -.55, 2.98, .24)                           # muzzle
    k.box("black", x, -.82, 3.02, .18, .06, .16)
    for s in (-1, 1):
        k.ball("white", x + s * .24, -.55, 3.36, .16)
        k.box("black", x + s * .22, -.8, 3.30, .1, .04, .15)
        k.ball("red", x + s * .16, -.55, 2.56, .14)              # bow tie
    k.box("cream", x, -.3, 1.50, 1.14, .4, .18)
