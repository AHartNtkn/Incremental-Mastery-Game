"""Giant Watering Can: the roof garden's water butt, rose and all."""
LIFE = dict(does="water", at=(2.65, 2.0, 2.6), face="back")


def draw(k):
    x, y, z = 1.55, 3.65, 2.65
    k.cyl("teal", x, y, z, .65, 1.45)
    k.cyl("cream", x, y, z + .4, .68, .25)
    k.cyl("teal", x, y, z + 1.45, .74, .18)
    k.cyl("navy", x, y, z + 1.63, .52, .04)
    for dx in (-.48, .48):   # the handle over the top
        k.box("teal", x + dx, y, z + 1.6, .18, .18, .7)
    k.box("teal", x, y, z + 2.2, 1.14, .18, .22)
    k.leaning("teal", x + .45, z + .35, x + 1.45, z + 1.65, y - .75, .3, .24)   # the spout and its rose
    k.disc("cream", x + 1.48, y - .9, z + 1.75, .34, .3)
    for dx, dz in ((-.13, -.1), (.13, -.1), (0, .13)):
        k.ball("navy", x + 1.48 + dx, y - .94, z + 1.75 + dz, .07)
    for s in k.solids:   # no shadow: it would repaint the upgrades beside it, whichever was bought first
        if s["tag"] == k.tag:
            s["no_shadow"] = True
