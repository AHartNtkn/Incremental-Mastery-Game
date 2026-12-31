"""Three flower pots."""


def draw(k):
    for x, y, r, mat in ((-2.2, 1.6, 1, "pink"), (.3, 2.6, 1.3, "yellow"), (2.6, 1.2, .9, "red")):
        k.cone("terracotta", x, y, 0, r * .7, r, r * 1.2)
        k.cyl("terracotta", x, y, r * 1.2, r * 1.12, r * .3)
        k.ball("leaf", x, y, r * 2.1, r * 1.05)
        k.ball("lightleaf", x - r * .4, y - r * .4, r * 2.5, r * .6)
        for dx, dz in ((-.5, 2.1), (.35, 2.6), (.1, 1.7)):
            k.ball(mat, x + dx * r, y - r * .95, dz * r, r * .22)
