"""Stitched Picnic Rug: a rectangle with stitches all the way round, two long sides and two short."""
LIFE = dict(does="picnic", at=(-1.45, 1.75, 2.72), face="front")


def draw(k):
    x, y, z = -1.35, 1.35, 2.68
    k.box("red", x, y, z, 2.0, 1.85, .06)
    for i in range(5):   # the stitches
        for yy in (y + .12, y + 1.55):
            k.box("cream", -2.03 + i * .34, yy, z + .06, .2, .17, .01)
    for i in range(1, 4):
        for xx in (-2.2, -.5):
            k.box("cream", xx, y + .12 + i * .36, z + .06, .15, .22, .01)
    k.box("wood", -1.85, 2.45, z + .06, .72, .5, .4)   # the basket
    k.ball("bread", -1.98, 2.55, z + .5, .2)
    k.ball("lettuce", -1.68, 2.55, z + .48, .18)
    for dx in (-.28, .28):
        k.box("lightwood", -1.85 + dx, 2.65, z + .5, .1, .1, .35)
    k.box("lightwood", -1.85, 2.65, z + .8, .66, .1, .1)
    k.cyl("white", -.95, 1.95, z + .06, .42, .08)        # a cake
    k.cyl("pink", -.95, 1.95, z + .14, .3, .3)
    k.cyl("cream", -.95, 1.95, z + .44, .31, .08)
    k.ball("apple", -.95, 1.92, z + .66, .15)
