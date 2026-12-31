"""The left-hand pond, with two lily pads."""


def draw(k):
    s = -1

    def pond():
        for dx, r in ((-.7, .85), (.7, .85), (0, .9)):
            k.cyl("water", 2.75 * s + dx, -1.1, 0, r, .08)
    k.on_ground(pond)
    for dx, y in ((-.7, -1.35), (.7, -.95)):
        x = 2.75 * s + dx
        k.cyl("leaf", x, y, .08, .62, .16)
        k.cyl("lightleaf", x, y, .22, .45, .06)
        k.turned("water", x + .28, y - .34, .26, .18, .52, .05, .7)
    if s > 0:
        k.ball("pink", 3.45, -1.15, .5, .28)
        k.ball("yellow", 3.45, -1.36, .74, .13)
    else:
        k.ball("pink", -3.45, -1.55, .5, .28)
        k.ball("yellow", -3.45, -1.76, .74, .13)
