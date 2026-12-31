"""Twin Paint Tins: one each side of the door, their brushes leaning out in mirror image."""

LIFE = dict(does="paint", at=(1.25, -.25, 0), face="front")


def draw(k):
    for side in (-1, 1):
        x = side * 1.15
        k.cyl("metal", x, -.82, 0, .34, .62)
        k.cyl("red", x, -.82, .15, .35, .28)
        k.cyl("red", x, -.82, .62, .27, .04)
        k.leaning("lightwood", x, .55, x + side * .14, 1.25, -.9, .14, .12)
        k.leaning("metal", x + side * .12, 1.15, x + side * .15, 1.33, -.92, .2, .12)
        k.ball("red", x + side * .16, -.86, 1.45, .18)
