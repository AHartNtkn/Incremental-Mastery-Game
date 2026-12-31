"""A red and white life ring hung on the stern."""


def draw(k):
    x, z = 2.66, 1.7
    k.disc("white", x, -.3, z, .5, .14)
    for dx, dz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        k.disc("red", x + .27 * dx, -.33, z + .27 * dz, .18, .04)
    k.disc("navy", x, -.36, z, .23, .06)
