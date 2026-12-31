"""Add up the digits: jars of 3, 5 and 2 marbles pour into the funnel mouth of one great flask, which holds all ten."""
import math

CY = 2.6
BASE, TOP, H = 2.9, 1.15, 4.9
SIDE = CY - .4            # the side jars' middle, front to back
NECK = 4.7                # where the flask ends and its mouth, the funnel, begins
SHELF = 3.7               # the side jars' shelves


def radius(z):
    return BASE + (TOP - BASE) * z / H


def front(x, z):
    return CY - math.sqrt(max(radius(z) ** 2 - x * x, 0))


def funnel(k, top, rim, ball, spots):
    """The flask's mouth: one flared glass jar with an orange rim, its yellow marbles seen at its front."""
    k.cone("glass", 0, CY, NECK, radius(NECK), rim - .08, top - NECK)
    k.cyl("orange", 0, CY, top, rim, .22)
    k.cyl("terracotta", 0, CY, top + .22, rim - .3, .05)
    for x, z in spots:
        k.ball("yellow", x, CY - rim - .05, z, ball, no_shadow=True)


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
    k.cone("glass", 0, CY, 0, BASE, radius(NECK), NECK)
    # ten marbles: three red, five yellow, two blue
    mats = ["red"] * 3 + ["yellow"] * 5 + ["blue"] * 2
    i = 0
    for row, n in enumerate((4, 3, 2, 1)):
        z = 2.35 + row * .6
        for j in range(n):
            k.ball(mats[i], (j - (n - 1) / 2) * .8, front(0, z) - .15, z, .34, no_shadow=True)
            i += 1
    k.door(0, front(0, 0) - .05, w=1.2, h=1.6, mat="purple")
    # the funnel holds five
    funnel(k, 6.6, 1.38, .25, ((-.6, 5.55), (0, 5.55), (.6, 5.55), (-.3, 6.2), (.3, 6.2)))
    for s in (-1, 1):
        x = s * 3.0
        k.cyl("lightwood", x, SIDE, 0, .7, .3)
        k.cyl("lightwood", x, SIDE, .3, .2, SHELF - .3)
        k.cyl("lightwood", x, SIDE, SHELF, 1.0, .25)
        # its tube: up and across into the funnel
        k.box("metal", x, SIDE - .18, SHELF + 1.3, .34, .34, 7.55 - SHELF - 1.3)
        k.box("metal", s * 2.23, SIDE - .18, 7.21, 1.88, .34, .34)
    jar(k, -3.0, SIDE, SHELF + .25, .68, 1.2, "red", .24, ((-.28, .3), (.28, .3), (0, .78)))
    jar(k, 3.0, SIDE, SHELF + .25, .68, 1.2, "blue", .24, ((-.28, .5), (.28, .5)))
