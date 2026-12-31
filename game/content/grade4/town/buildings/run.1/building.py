"""Add up the digits: jars of 3, 5 and 2 marbles pour into one funnel, and one great flask holds all ten."""
import math

CY = 2.6
BASE, TOP, H = 2.9, 1.15, 4.9
SIDE = CY - .4            # the side jars' middle, front to back


def radius(z):
    return BASE + (TOP - BASE) * z / H


def front(x, z):
    return CY - math.sqrt(max(radius(z) ** 2 - x * x, 0))


def jar(k, x, y, z, r, h, mat, ball, spots):
    """A glass jar with an orange rim and a cork, its marbles seen at its front."""
    k.cyl("orange", x, y, z, r, .2)
    k.cyl("glass", x, y, z + .2, r - .05, h)
    k.cyl("orange", x, y, z + h + .2, r - .15, .22)
    k.cyl("lightwood", x, y, z + h + .42, r * .45, .22)
    for dx, dz in spots:
        k.ball(mat, x + dx, y - r - .12, z + .2 + dz, ball, no_shadow=True)


def draw(k):
    # the flask, clear to begin with
    k.cone("glass", 0, CY, 0, BASE, TOP, H)
    k.cyl("glass", 0, CY, H, TOP, .7)
    # ten marbles: three red, five yellow, two blue
    mats = ["red"] * 3 + ["yellow"] * 5 + ["blue"] * 2
    i = 0
    for row, n in enumerate((4, 3, 2, 1)):
        z = 2.45 + row * .68
        for j in range(n):
            k.ball(mats[i], (j - (n - 1) / 2) * .82, front(0, z) - .15, z, .37, no_shadow=True)
            i += 1
    k.door(0, front(0, 0) - .05, w=1.2, h=1.6, mat="purple")
    # the funnel
    k.cone("white", 0, CY, 5.6, .55, 2.0, 1.2)
    k.cyl("orange", 0, CY, 6.8, 2.1, .25)
    k.cyl("terracotta", 0, CY, 7.05, 1.75, .05)
    # three small jars: 3, 5 and 2
    jar(k, 0, CY, 7.1, .85, 1.25, "yellow", .23, ((-.48, .35), (0, .35), (.48, .35), (-.25, .85), (.25, .85)))
    for s in (-1, 1):
        x = s * 3.0
        k.cyl("lightwood", x, SIDE, 0, .7, .3)
        k.cyl("lightwood", x, SIDE, .3, .2, 4.3)
        k.cyl("lightwood", x, SIDE, 4.6, 1.0, .25)
        # its tube: up, across and down into the funnel
        k.box("metal", x, SIDE - .18, 5.9, .34, .34, 2.35)
        k.box("metal", s * 2.37, SIDE - .18, 7.95, 1.6, .34, .34)
        k.box("metal", s * 1.74, SIDE - .18, 7.05, .34, .34, 1.2)
    jar(k, -3.0, SIDE, 4.85, .68, 1.2, "red", .24, ((-.28, .3), (.28, .3), (0, .78)))
    jar(k, 3.0, SIDE, 4.85, .68, 1.2, "blue", .24, ((-.28, .5), (.28, .5)))
