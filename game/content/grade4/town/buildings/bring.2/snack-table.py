"""Giant Cookie to Share: one huge chocolate chip cookie, cut into four quarters exactly alike."""

LIFE = dict(does="picnic", at=(-.15, 1.6, 3.7), face="front")


def draw(k):
    x, y = -.12, .8
    k.cyl("darkwood", x, y, 3.7, .22, .4)
    k.cyl("blue", x, y, 4.05, .7, .14)
    k.cyl("crust", x, y, 4.19, .6, .16)
    k.box("white", x, y - .6, 4.35, .13, 1.2, .02)
    k.box("white", x, y - .07, 4.35, 1.2, .14, .02)
    for dx, dy in ((-.3, -.27), (.27, -.3), (-.26, .28), (.32, .25)):
        k.box("chocolate", x + dx, y + dy, 4.36, .16, .14, .03)
