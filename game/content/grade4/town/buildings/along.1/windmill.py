"""A windmill with three red sails, turning at the back of the roof."""
import math


def draw(k):
    x, y, z = -2.7, 3.2, 7.45
    k.cone("cream", x, y, 4.95, .45, .22, z - 4.95)
    for a in range(4):
        ux, uz = math.cos(math.pi * (a / 2 + .25)), math.sin(math.pi * (a / 2 + .25))
        k.leaning("red", x + .2 * ux, z + .2 * uz, x + 1.45 * ux, z + 1.45 * uz, y - .5, .2, .12)
        k.leaning("white", x + .55 * ux - .2 * uz, z + .55 * uz + .2 * ux, x + 1.45 * ux - .2 * uz, z + 1.45 * uz + .2 * ux, y - .56, .4, .08)
    k.disc("brass", x, y - .66, z, .26, .2)
