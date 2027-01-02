"""The right eye, wide awake."""


def draw(k):
    x, z = 1 * 1.9, 5.0
    k.disc("white", x, -.18, z, 1.0, .03)
    k.disc("blue", x, -.21, z, .6, .03)
    k.disc("black", x, -.24, z, .33, .03)
    k.disc("white", x - .2, -.27, z + .22, .15, .03)
