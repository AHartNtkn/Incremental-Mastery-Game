"""The right garage opens: the hose engine, a white coil on its nose."""


def draw(k):
    x = 3.1
    k.box("cream", x, -.14, 0, 2.2, .08, 2.55)
    k.box("black", x, -.2, 0, 1.96, .06, 2.4)
    for s in (-.6, .6):
        k.box("black", x + s, -.66, 0, .4, .4, .45)
    k.box("red", x, -.62, .3, 1.8, .4, 1.8)
    k.box("window", x, -.68, 1.25, 1.45, .06, .65)
    k.box("white", x, -.74, .38, 1.9, .12, .26)
    k.disc("white", x, -.76, .92, .42, .08)
    k.disc("metal", x, -.8, .92, .17, .04)
    k.box("yellow", x, -.56, 2.1, 1.3, .3, .2)
