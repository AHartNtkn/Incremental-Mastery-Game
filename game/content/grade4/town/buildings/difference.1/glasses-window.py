"""A wing with a tall shop window."""


def draw(k):
    x = 2.9
    k.box("greenblock", x, 0, 0, 1.6, .8, 2.35)
    k.box("cream", x + .04, -.08, 2.25, 1.68, .92, .18)
    k.window(x, 0, .42, w=1.15, h=1.6)
