"""What the rocket and its upgrades share: the measures, and a round window painted on the rocket's side."""
import math

CY, R = 1.7, 1.36          # the rocket's middle from the front, and its radius
DECK = 2.9                 # the top of the launch pad
FOOT, TOP = 3.6, 9.0       # where the rocket's white body starts and ends
TANK = 4.1                 # the middle of each fuel tank


def face(a):
    return CY - math.sqrt(R * R - a * a)


def circle(k, mat, x, z, rx, out, **kw):
    """A circle painted round the rocket, thin strip by thin strip, so that it is seen whole and level."""
    n = round(rx * 20)
    for j in range(n):
        dx = -rx + (j + .5) * 2 * rx / n
        y = face(x + dx) - out
        h = 2 * rx * 10 / 7 * math.sqrt(1 - (dx / rx) ** 2)
        k.box(mat, x + dx, y, z + face(0) - face(x + dx) - h / 2, 2 * rx / n + .02, out + .05, h, no_shadow=True, **kw)


def tank(k, x, bands, mat, colour):
    """The tall part of a fuel tank: one bright band for each one in its digit, and its pipe to the pad."""
    s = 1 if x < 0 else -1
    k.cyl("white", x, .95, 1.75, .74, 4.75)
    for i in range(bands):
        k.cyl(mat, x, .95, 1.95 + i * .9, .8, .55, colour=colour)
    k.cyl("metal", x, .95, 6.5, .8, .25)
    k.ball(mat, x, .95, 6.65, .6, .8, colour=colour)
    k.rod(mat, x + s * 1.05, .7, .9, .27, .9, colour=colour)
