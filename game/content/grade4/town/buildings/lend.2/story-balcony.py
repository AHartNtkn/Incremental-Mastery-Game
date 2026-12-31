"""Storytime Balcony: an upstairs door opens onto a balcony across the bar, where stories are read."""

LIFE = dict(does="story", at=(-.6, -.1, 4.12), face="front")


def draw(k):
    k.door(-1.62, .24, 4.1, w=.95, h=1.65, mat="red")
    k.box("wood", -.78, -.4, 3.92, 3.3, .66, .2)
    for i in range(7):
        k.box("yellow", -2.34 + i * .52, -.42, 4.12, .16, .12, .66)
    k.box("yellow", -.78, -.46, 4.74, 3.36, .16, .2)
    for x in (-2.38, .82):   # a lantern at each corner
        k.ball("lamp", x, -.4, 5.14, .2)
    # the storybook, open on the rail: red covers, two pages that rise from the fold
    x, z = .25, 5.2
    for side in (-1, 1):
        k.leaning("red", x, z - .08, x + side * .76, z + .22, -.52, .82, .1)
        k.leaning("white", x + side * .04, z, x + side * .66, z + .26, -.6, .6, .08)
        for dz in (-.13, .1):
            k.leaning("metal", x + side * .14, z + .04 + dz, x + side * .54, z + .2 + dz, -.63, .08, .04)
    k.box("red", x, -.64, z - .34, .1, .08, .72)
