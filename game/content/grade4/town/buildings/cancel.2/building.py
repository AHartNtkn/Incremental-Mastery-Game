"""Divide both and go on: a wood turner's doll workshop. Two great nesting dolls, a top number and a bottom number, have opened:
each family steps down to a smaller doll and a smaller one still, always both together. Its upgrades paint them and add the loft."""

BIG, MID, SMALL = 1.28, .64, .44
TOP = 2.62
GAP = .72    # how far a great doll's upper half is lifted   # the workshop's flat roof
# where each family stands: (x, y, z), mirrored left and right
BIGS, MIDS, SMALLS = (2.66, 1.45, 0), (.68, .9, TOP), (.98, -1.3, .16)
SIDES = (-1, 1)


def near(y, z, step):
    """A step toward us that leaves a thing where it is in the picture: paint goes on top of bare wood this way."""
    return y - step, z + step


def great_body(k, x, y, z, mat, step=0):
    """The great doll's two halves and head, the upper half lifted off the lower."""
    R = BIG
    y, z = near(y, z, step)
    k.cone(mat, x, y, z, R * .8, R, R * .45)
    k.cone(mat, x, y, z + R * .45, R, R * .93, R * .65)
    k.cone(mat, x, y, z + R * 1.1 + GAP, R * .93, R * .74, R * .55)
    k.ball(mat, x, y, z + R * 2.45 + GAP, R * .8)


def great_rims(k, x, y, z, mat, step=0):
    R = BIG
    y, z = near(y, z, step)
    k.cyl(mat, x, y, z + R * 1.1 - .14, R * 1.04, .2)
    k.cyl(mat, x, y, z + R * 1.1 + GAP - .05, R * 1.04, .2)


def little_body(k, x, y, z, R, mat, step=0):
    """A smaller doll, standing in the open lower half it came out of."""
    y, z = near(y, z, step)
    k.cone(mat, x, y, z, R * .75, R * 1.02, R * .55)
    z += R * .42
    k.ball(mat, x, y, z + R * .9, R * .95, 1.1)
    k.ball(mat, x, y, z + R * 2.2, R * .84)


def little_rim(k, x, y, z, R, mat, step=0):
    y, z = near(y, z, step)
    k.cyl(mat, x, y, z + R * .48, R * 1.11, max(.16, R * .2))


def face(k, x, y, z, hr):
    """z is the head's middle and hr its size; y the doll's middle."""
    fr, fy, fz = hr * .76, y - hr - .07, z - hr * .06
    k.disc("cream", x, fy, fz, fr, hr * .5, no_shadow=True, colour="#ffeea2")
    e = max(.14, fr * .2)
    for s in SIDES:
        k.box("black", x + s * fr * .4, fy - .08, fz - e * .2, e, .08, e * 1.5, no_shadow=True)
        k.box("pink", x + s * fr * .57, fy - .09, fz - fr * .42, max(.16, fr * .32), .08, max(.14, fr * .2), no_shadow=True)
    k.box("red", x, fy - .1, fz - fr * .57, max(.2, fr * .36), .08, max(.12, fr * .16), no_shadow=True)
    k.box("wood", x, fy - .1, fz + fr * .52, fr * 1.25, .08, fr * .36, no_shadow=True)


def apron_at(x, y, z, R, little):
    """The middle and size of a doll's apron."""
    if little:
        return x, y - R * .95 - .12, z + R * 1.4, R * .46
    return x, y - R - .06, z + R * .62, R * .48


def point(k, x, y, z, R, hr, band, step=0):
    """A sharpened pencil point for a hat."""
    y, z = near(y, z, step)
    base = z + hr * .7
    k.cyl(band, x, y, base - R * .06, hr * (.8 if step > .02 else .74), R * .2)
    tall = hr * (1.35 if step > .02 else .95)
    k.cone("bread", x, y, base + R * .14, hr * .7, hr * .2, tall)
    k.cone("black", x, y, base + R * .14 + tall, hr * .2, 0, hr * .42)


def draw(k):
    # the workshop: plain planks, a flat roof for the dolls to stand on
    k.box("lightwood", 0, 0, 0, 2.86, 2.8, 2.4)
    k.box("cream", 0, -.14, 2.4, 2.9, 3.0, .22)
    k.door(0, 0)
    for s in SIDES:
        # the great doll, open: somebody is looking out of the gap
        x, y, z = s * BIGS[0], BIGS[1], BIGS[2]
        great_body(k, x, y, z, "bread")
        k.cyl("black", x, y, z + BIG * 1.1, BIG * .78, GAP)
        for e in (-.3, .3):
            k.box("white", x + e, y - BIG * .8 - .08, z + BIG * 1.1 + .18, .36, .1, .46, no_shadow=True)
            k.box("black", x + e - s * .06, y - BIG * .8 - .14, z + BIG * 1.1 + .22, .18, .08, .28, no_shadow=True)
        great_rims(k, x, y, z, "wood")
        face(k, x, y, z + BIG * 2.45 + GAP, BIG * .8)
        ax, ay, az, ar = apron_at(x, y, z, BIG, False)
        k.disc("cream", ax, ay, az, ar, BIG * .5, no_shadow=True)
        hr = BIG * .8
        k.cyl("wood", x, y, z + BIG * 2.45 + GAP + hr * .7 - .08, hr * .8, .26)
        k.cone("bread", x, y, z + BIG * 2.45 + GAP + hr * .7 + .18, hr * .66, hr * .3, hr * .34)
        # the next one, and the one after
        for (dx, dy, dz), R in ((MIDS, MID), (SMALLS, SMALL)):
            x = s * dx
            little_body(k, x, dy, dz, R, "bread")
            little_rim(k, x, dy, dz, R, "wood")
            zh = dz + R * .42 + R * 2.2
            face(k, x, dy, zh, R * .84)
            ax, ay, az, ar = apron_at(x, dy, dz, R, True)
            k.disc("cream", ax, ay, az, ar, R * .5, no_shadow=True)
            point(k, x, dy, zh, R, R * .84, "wood")
