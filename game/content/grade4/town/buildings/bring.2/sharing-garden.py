"""Fair Share Garden: nine tulips shared into three tubs, three in each."""

LIFE = dict(does="water", at=(-2.6, 1.5, 3.7), face="back")


def draw(k):
    for x, mat in ((-2.77, "red"), (-2.05, "yellow"), (-1.33, "pink")):
        k.cyl("terracotta", x, 2.75, 3.7, .33, .55)
        k.cyl("soil", x, 2.75, 4.25, .28, .06)
        for dx, up in ((-.22, .05), (0, .5), (.22, .05)):
            k.box("leaf", x + dx, 2.75, 4.3, .12, .12, .35 + up)
            k.ball("lightleaf", x + dx, 2.6, 4.35, .17)
            k.ball(mat, x + dx, 2.75, 4.75 + up, .22)
