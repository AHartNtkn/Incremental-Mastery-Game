"""Giant Carrot: taller than a resident and only half pulled, leaning out of its fenced bed."""


def draw(k):
    x, y = 5.0, .55
    k.box("soil", x - .03, y - .75, 0, 1.8, 1.5, .18)
    for i in range(20):   # the root, from its tip up to its broad shoulder, leaning
        t = i / 19
        k.ball("orange", x - .35 + .6 * t, y, .25 + 2.0 * t, .14 + .59 * t ** .8)
    for dx, z, w in ((-.3, .85, .42), (.1, 1.5, .6), (-.3, 1.95, .5)):   # its creases
        k.box("terracotta", x + dx, y - .7, z, w, .08, .11)
    for dx, z, r in ((-.3, 3.0, .26), (.55, 3.0, .26), (.15, 3.25, .3)):
        k.cyl("leaf", x + .25 + dx * .3, y, 2.7, .09, z - 2.8)
        k.ball("lightleaf" if r > .28 else "leaf", x + dx * .9 + .12, y, z, r, 1.6)
    for yy in (y - .78, y + .7):
        k.box("white", x, yy, .22, 1.8, .09, .12)
    for dx in (-.83, .83):
        for yy in (y - .82, y + .66):
            k.box("white", x + dx, yy, 0, .14, .14, .5)
