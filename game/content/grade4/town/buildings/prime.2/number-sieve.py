"""Number Sieve: the numbers that split fall through the mesh; the golden primes stay on top."""
import math

LIFE = dict(does="sift numbers", at=(-.4, 1.0, 3.23), face="left")


def draw(k):
    x, y, z = -1.8, .9, 3.23
    for a in (-.68, .68):
        k.box("darkwood", x + a, y, z, .16, .3, .9)
    k.cyl("teal", x, y, z + .8, .88, .34)
    k.cyl("black", x, y, z + 1.14, .73, .02)
    for a in (-.4, 0, .4):
        half = math.sqrt(.73 ** 2 - a * a)
        k.box("metal", x + a, y - half, z + 1.14, .1, 2 * half, .04, no_shadow=True)
        k.box("metal", x, y + a - .05, z + 1.14, 2 * half, .1, .04, no_shadow=True)
    for a, b in ((-.3, .2), (.3, .2), (0, -.3)):
        k.ball("yellow", x + a, y + b, z + 1.4, .24)
    for a, b, h in ((-.3, -.35, .16), (.05, -.45, .16), (.35, -.3, .16), (.05, -.3, .52)):
        k.ball("blue", x + a, y + b, z + h, .16)
