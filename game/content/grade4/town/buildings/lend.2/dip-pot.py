"""Strawberry Dip: a pot of melted chocolate on its little stove, and a plate of strawberries to dip."""

LIFE = dict(does="dip", at=(-4.2, .15, 0), face="front")


def draw(k):
    x, y = -4.2, -.68
    k.box("black", x, y - .36, 0, .86, .72, .3)
    k.box("orange", x, y - .4, .06, .34, .06, .2)
    k.cyl("red", x, y, .3, .46, .6)
    k.cyl("white", x, y, .86, .47, .12)
    k.cyl("cocoa", x, y, .95, .42, .06)
    for dx, h in ((-.2, .3), (.12, .18)):   # it runs over
        k.box("cocoa", x + dx, y - .5, .96 - h, .13, .06, h)
    for dx, dy, h in ((-.26, .1, .7), (.24, -.05, .55)):
        k.box("lightwood", x + dx, y + dy, .98, .11, .11, h)
        k.ball("apple", x + dx, y + dy, .98 + h + .1, .22)
        k.ball("leaf", x + dx, y + dy, .98 + h + .3, .09)
    k.cyl("white", x, y - .24, 0, .28, .1)
    for dx, dy in ((-.12, .02), (.16, .08), (0, -.16)):
        k.ball("apple", x + dx * .9, y - .24 + dy * .5, .22, .14)
