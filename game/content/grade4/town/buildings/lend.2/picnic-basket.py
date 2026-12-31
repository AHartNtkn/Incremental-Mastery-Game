"""Quarter Sandwich Basket: a basket holding one sandwich cut into four, ready to take out."""
import math

LIFE = dict(does="picnic", out=True)


def draw(k):
    x = -1.45
    for i in range(21):   # the handle, high behind the sandwich
        a = math.pi * i / 20
        k.ball("darkwood", x - .6 * math.cos(a), -.4, .5 + 1.05 * math.sin(a), .09)
    k.box("card", x, -1.12, 0, 1.3, .8, .46)
    for i in range(4):   # its weave
        k.box("wood", x - .46 + i * .31, -1.15, 0, .13, .06, .46)
    k.box("wood", x, -1.17, .4, 1.38, .9, .12)
    for dx in (-.31, .31):   # four quarters of one sandwich
        for y in (-1.1, -.64):
            k.box("lettuce", x + dx, y, .52, .52, .36, .09)
            k.box("crust", x + dx, y, .61, .5, .36, .1)
            k.box("cream", x + dx, y + .08, .71, .3, .2, .04)
