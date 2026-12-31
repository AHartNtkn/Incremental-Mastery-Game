"""Sharing Cart: a little handcart with a bar already snapped into quarters, to wheel round to friends."""

LIFE = dict(does="share", out=True)


def draw(k):
    x = 3.84
    k.box("red", x, -1.05, .34, 1.4, .8, .46)
    k.box("white", x, -1.09, .76, 1.48, .9, .1)
    for dx in (-.48, .48):
        k.disc("black", x + dx, -1.18, .3, .3, .16)
        k.disc("yellow", x + dx, -1.2, .3, .12, .06)
    k.leaning("darkwood", x - .68, .66, x - .76, 1.05, -.75, .14, .14)
    for dx in (-.33, .33):
        for y in (-1.04, -.6):
            k.box("cocoa", x + dx, y, .86, .52, .32, .14, colour="#5e3b32")
            k.box("cocoa", x + dx, y + .07, 1.0, .3, .18, .06, colour="#a57c5f")
