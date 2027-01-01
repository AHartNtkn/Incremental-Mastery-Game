"""Add up the lines: a greengrocer's whose roof grows rows of vegetables, each row one place further along than the row
below it, over a white line: long addition, set out in beds. An empty pot stands where a nought goes."""

C, H = 1.3, 3.0   # one place, and the shop's height


def bed(k, cx, y):
    """A planter four places long."""
    w = 4 * C
    k.box("lightwood", cx, y, H, w + .1, .14, .45)
    k.box("soil", cx, y + .14, H, w, .86, .25)
    for s in (-1, 1):
        k.box("lightwood", cx + s * w / 2, y + .14, H, .14, .86, .45)


def draw(k):
    k.box("blue", 0, 0, 0, 8.0, 4.4, H)
    k.box("cream", 0, 0, H, 8.0, 4.4, .06)
    k.box("metal", 0, .15, H + .06, 7.7, 4.1, .03)
    for cx, y, leaf, fruit in ((-C, 0, "lightleaf", "red"), (0, 1.15, "leaf", "lightleaf")):
        bed(k, cx, y)
        for i in range(4):
            x = cx + (i - 1.5) * C
            k.ball(leaf, x, y + .5, H + .48, .42)
            k.ball(fruit, x + .1, y + .28, H + .68, .2)
    pot(k, 2.5 * C, 1.65)
    k.box("white", 0, -.26, H - .25, 8.3, .26, .22)   # the line they are added under
    k.door(0, 0, 0)
    for x in (-2.55, 2.55):
        k.window(x, 0, 1.2, 1.0, .85)


def pot(k, x, y):
    k.cone("terracotta", x, y, H + .06, .3, .44, .6)
    k.cyl("terracotta", x, y, H + .6, .52, .18)
    k.cyl("soil", x, y, H + .78, .37, .02)
