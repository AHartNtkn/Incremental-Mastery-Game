"""The caterpillar house on its first day: a number walks along its back, and the tail holds up the last digit."""
import math


def oval(k, mat, x, y, z, rx, rz, d, **kw):
    """A flat oval facing us: rz = 10/7 rx looks round."""
    planes = [((0, -1, 0), -y), ((0, 1, 0), y + d)]
    for i in range(40):
        a = 2 * math.pi * i / 40
        n = (math.cos(a) / rx, 0, math.sin(a) / rz)
        L = math.hypot(n[0], n[2])
        planes.append(((n[0] / L, 0, n[2] / L), (n[0] * x + n[2] * z + 1) / L))
    k.poly(mat, planes, (x - rx, y, z - rz), (x + rx, y + d, z + rz), **kw)


def draw(k):
    def dish():
        k.poly("glass", [((math.cos(i / 40 * 2 * math.pi) / 3.86, math.sin(i / 40 * 2 * math.pi) / 1.13, 0),
                          1 + math.cos(i / 40 * 2 * math.pi) / 3.86 * 0 + math.sin(i / 40 * 2 * math.pi) / 1.13 * -.75) for i in range(40)]
               + [((0, 0, -1), 0), ((0, 0, 1), .04)], (-3.86, -1.88, 0), (3.86, .38, .04))
        for i in range(260):
            a = 2 * math.pi * i / 260
            x, y = 3.86 * math.cos(a), -.75 + 1.13 * math.sin(a)
            k.cyl("teal", x, y, 0, .11, .12, no_shadow=True)
            k.cyl("glass", x, y, .1, .11, .2, no_shadow=True)
    k.on_ground(dish)
    # legs
    for x in (-3.35, -1.6, -.45, .8, 2.75):
        k.box("black", x, -.8, 0, .3, .24, 1.0)
        k.box("black", x + .08, -1.0, 0, .48, .4, .22)
    # the head, held up, the door under its chin
    k.ball("green", -2.55, .25, 1.4, 1.1)
    k.ball("green", -2.55, .1, 3.4, 1.38, 1.15)
    for x in (-3.08, -2.02):
        k.ball("white", x, -1.1, 3.95, .42, 1.2)
        k.ball("black", x + .08, -1.57, 3.9, .21, 1.25)
    k.box("black", -2.55, -1.38, 2.75, .9, .1, .16)
    for x in (-3.05, -2.05):
        k.box("black", x, -1.32, 2.87, .2, .1, .2)
    # two little rooms of the body, the second wearing its digit
    k.ball("green", -.8, .3, 1.7, .9, 1.15)
    k.ball("green", .55, .3, 1.7, .9, 1.15)
    oval(k, "white", .55, -.72, 1.9, .5, .75, .12)
    k.box("white", .55, -.76, 1.2, .72, .1, 1.45, text="7", ink="navy", letter=2)
    # the tail, lifted up: the last digit
    k.ball("green", 2.55, .4, 1.55, 1.15, 1.15)
    k.ball("orange", 2.55, .25, 3.55, .95, 1.2)
    oval(k, "white", 2.55, -.8, 3.6, .65, .93, .12)
    k.box("white", 2.55, -.84, 2.85, .72, .1, 1.5, text="5", ink="navy", letter=2)
    k.door(-2.55, -1.15)
