"""The left garage opens: a fire engine with a blue lamp looks out."""


def draw(k):
    x = -3.1
    k.box("cream", x, -.14, 0, 2.2, .08, 2.55)
    k.box("black", x, -.2, 0, 1.96, .06, 2.4)
    for s in (-.6, .6):
        k.box("black", x + s, -.66, 0, .4, .4, .45)
    k.box("red", x, -.62, .3, 1.8, .4, 1.8)
    k.box("window", x, -.68, 1.25, 1.45, .06, .65)
    k.box("white", x, -.74, .38, 1.9, .12, .26)
    for s in (-.55, .55):
        k.box("lamp", x + s, -.7, .75, .36, .06, .34)
    k.box("blue", x, -.56, 2.1, .7, .3, .28)
