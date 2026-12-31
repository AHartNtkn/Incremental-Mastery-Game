"""Long division: a stock rack whose goods lift brings down one crate at a time to the packing room, where it is shared into
tubs until the shelves are empty, and what will not go round is left over."""


def crate(k, x, y, z, w=1.15, h=1.15, d=1.1):
    k.box("card", x, y, z, w, d, h)
    k.box("cream", x, y - .04, z + h * .3, w * .46, .08, h * .34)
    k.box("tape", x, y - .02, z + h - .02, .26, d + .04, .06)


def cat(k, x, y, z):
    """Sitting up there, watching, its tail hung over the edge."""
    k.ball("orange", x, y + .15, z + .45, .6)
    k.ball("cream", x, y - .3, z + .42, .3)
    k.ball("orange", x, y - .2, z + 1.25, .5)
    for side in (-1, 1):
        k.cone("orange", x + side * .32, y - .1, z + 1.55, .25, 0, .85)
        k.box("black", x + side * .22, y - .76, z + 1.27, .12, .1, .16)
        k.ball("cream", x + side * .24, y - .55, z + .12, .17)
    k.ball("cream", x, y - .65, z + 1.06, .18)
    k.box("orange", x + .55, y - .55, z - 1.2, .24, .2, 1.45)
    k.ball("cream", x + .55, y - .45, z - 1.2, .17)


def tub(k, x, y, z, mat):
    k.cyl(mat, x, y, z, .68, .95)
    k.cyl("cream", x, y, z + .8, .74, .2)
    k.cyl("black", x, y, z + 1.0, .56, .05)
    for dx, dy in ((-.26, -.18), (.26, -.18), (0, .24)):
        k.ball("yellow", x + dx, y + dy, z + 1.15, .22)


def division(k, x, y, z):
    """The sign over the way in."""
    k.box("darkwood", x, y - .1, z, 1.64, .12, 1.45)
    k.box("cream", x, y - .16, z + .12, 1.4, .12, 1.2)
    k.box("black", x, y - .2, z + .62, .9, .1, .18)
    for dz in (.2, 1.02):
        k.box("black", x, y - .2, z + dz, .3, .1, .2)


def draw(k):
    # the rack: shelves of lots still waiting their turn
    for y in (0, 1.6):
        for x in (-4.25, -1.05):
            k.box("teal", x, y, 0, .35, .3, 9.9)
    for z in (3.6, 6.15, 8.7):
        k.box("purple", -2.65, -.05, z, 3.6, 1.95, .35)
    for z, xs in ((3.95, (-3.4, -1.9)), (6.5, (-3.4, -1.9)), (9.05, (-3.4,))):
        for x in xs:
            crate(k, x, .25, z)
    cat(k, -1.95, .2, 9.05)
    # its ground floor: the way in
    k.box("teal", -2.65, .15, 0, 3.0, 1.6, 3.6)
    k.door(-2.65, .15)
    division(k, -2.65, 0, 2.08)

    # the lift, bringing the next one down
    for x in (-.55, 1.25):
        k.box("teal", x, .5, 0, .3, .3, 10.6)
    k.box("teal", .35, .5, 10.6, 2.1, .3, .4)
    k.disc("yellow", .35, .25, 10.85, .68, .25)
    k.disc("black", .35, .2, 10.85, .2, .1)
    for x in (-.15, .85):
        k.box("black", x, .5, 6.0, .12, .12, 4.7)
        k.leaning("black", x, 6.0, .35, 7.0, .45, .12, .12)
    k.box("yellow", .35, -.15, 4.1, 1.65, 1.4, .35)
    k.box("card", .35, .05, 4.45, 1.3, 1.15, .9)
    k.box("cream", .35, .01, 4.65, .6, .08, .4)
    k.box("black", .35, .15, 5.35, 1.1, .95, .04)
    for dx, dy, dz in ((-.3, .35, 0), (.3, .35, 0), (-.3, .8, 0), (.3, .8, 0), (0, .55, .28)):
        k.ball("yellow", .35 + dx, dy, 5.45 + dz, .24)

    # the packing house, a tub for each share
    k.box("purple", 2.9, .2, 0, 3.1, 2.7, 3.2)
    k.box("cream", 2.9, .14, 2.95, 3.2, .1, .25)
    k.box("lightwood", 2.9, .05, 3.2, 3.4, 3.0, .35)
    k.windows((2.15, 3.65), .2, .9, .8, 1.2)
    tub(k, 2.9, 2.35, 3.55, "blue")
    tub(k, 2.1, .85, 3.55, "red")
    tub(k, 3.7, .85, 3.55, "yellow")

    # and the one that would not go round
    k.cyl("teal", .35, -.5, 0, .55, .18)
    k.cyl("cream", .35, -.5, .18, .45, .05)
    k.ball("yellow", .35, -.5, .46, .32)
