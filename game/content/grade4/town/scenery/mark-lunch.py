"""A flask with its cup beside it, steaming."""


def draw(k):
    k.cyl("red", -.3, .9, 0, .8, 2.6)
    k.cyl("white", -.3, .9, .9, .83, .5)
    k.cone("metal", -.3, .9, 2.6, .8, .5, .4)
    k.cyl("red", -.3, .9, 3, .5, .6)
    k.cyl("red", 1.2, .6, 0, .5, .8)
    k.cyl("cocoa", 1.2, .6, .78, .4, .05)
    k.ball("white", 1.2, .5, 1.3, .2, no_shadow=True)
    k.ball("white", 1.35, .5, 1.75, .15, no_shadow=True)
