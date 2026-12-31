"""A little round table with two sundaes at either side."""


def draw(k):
    for x in (-3.1, 3.1):
        k.cyl("metal", x, -1.45, 0, .14, .7)
        k.cyl("white", x, -1.45, .65, .55, .16)
        for dx, mat in ((-.3, "pink"), (.3, "cocoa")):
            k.cone("teal", x + dx, -1.45, .8, .1, .24, .3)
            k.ball(mat, x + dx, -1.45, 1.1, .24)
        for side in (-1.05, 1.05):
            k.cyl("metal", x + side, -1.45, 0, .1, .35)
            k.cyl("teal", x + side, -1.45, .35, .34, .16)
