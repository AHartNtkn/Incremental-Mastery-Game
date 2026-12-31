"""Keep adding the same amount: a flower pot house whose stem climbs a rod, one leaf pair higher at each equal step."""


def draw(k):
    k.cone("terracotta", 0, 2, 0, 1.75, 2.35, 3.2)
    k.cyl("terracotta", 0, 2, 3.2, 2.65, .85)
    k.cyl("soil", 0, 2, 4.0, 2.3, .1)
    k.door(0, .12, w=1.1, h=1.6, mat="green")
    k.window(-1.15, .42, 1.7, .6, .7)
    k.window(1.15, .42, 1.7, .6, .7)
    k.box("lightwood", .55, 2.2, 4, .16, .16, 6.4)
    k.cyl("leaf", 0, 2, 4, .2, 5.2)
    for step in range(4):
        z = 4.9 + step * 1.25
        k.box("red", .55, 2.1, z, .3, .3, .14)
        for side in (-1, 1):
            r = 1.05 - .14 * step
            k.ball("lightleaf" if (step + side) % 4 else "leaf", side * r * 1.05, 1.9, z + .12, r, .42)
    k.ball("pink", 0, 1.8, 9.7, .8, .7)
    k.ball("yellow", 0, 1.35, 9.85, .38)
