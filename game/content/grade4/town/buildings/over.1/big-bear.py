"""The prize booth in the left tower: a big yellow bear with a red bow tie, waiting to be won."""


def draw(k):
    x, y, z = -5.15, .1, .75
    k.box("navy", x, .12, .7, 1.35, .08, 2.25)
    k.box("cream", x, -.15, .55, 1.6, .35, .22)
    k.ball("yellow", x, y, z + .55, .56)                       # body
    k.ball("cream", x, y - .42, z + .4, .28, 1.1)              # tummy
    for s in (-1, 1):
        k.ball("yellow", x + s * .5, y - .2, z + .62, .22, 1.3)    # arms
        k.ball("yellow", x + s * .34, y - .45, z + .14, .25)       # feet
        k.ball("cream", x + s * .34, y - .68, z + .14, .11)
        k.ball("yellow", x + s * .4, y - .05, z + 1.85, .22)       # ears
        k.ball("pink", x + s * .4, y - .24, z + 1.87, .1)
    k.ball("yellow", x, y - .1, z + 1.45, .5)                  # head
    k.ball("cream", x, y - .52, z + 1.28, .23)                 # muzzle
    k.box("black", x, y - .78, z + 1.32, .2, .08, .14)
    for s in (-1, 1):
        k.box("black", x + s * .2, y - .62, z + 1.55, .1, .1, .15)
        k.ball("red", x + s * .2, y - .6, z + .98, .17, .8)    # bow tie
    k.ball("red", x, y - .64, z + .98, .1)
