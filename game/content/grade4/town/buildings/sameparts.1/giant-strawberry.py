"""A strawberry as big as a resident."""

def draw(k):
    x, y = -4.3, -1.38
    k.cone("red", x, y, .02, .18, .54, .8)
    k.ball("red", x, y, .8, .54, .5)
    for dx, z in ((-.22, .7), (.16, .46), (.26, .84), (-.04, .28)):
        k.ball("yellow", x + dx, y - .54, z, .07, no_shadow=True)
    for dx in (-.34, 0, .34):
        k.ball("leaf", x + dx, y - .04, 1.08 - abs(dx) * .25, .2)
