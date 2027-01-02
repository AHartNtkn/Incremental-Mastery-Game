"""What more than one file of the duck counter draws with, so that pieces which meet agree."""
import math

CZ = 7.1                                     # the middle of the giant clicker
WINDOWS = (-1.95, 1.95)


def duck(k, x, mat):
    y, z = -.45, 2.96
    k.ball(mat, x - .12, y, z + .34, .5, .85)                    # body
    k.ball(mat, x - .55, y, z + .66, .2)                         # tail
    k.ball(mat, x + .18, y - .1, z + 1.18, .4)                   # head
    k.box("orange", x + .62, y - .34, z + .92, .36, .3, .26)     # beak
    k.box("black", x + .28, y - .54, z + 1.24, .14, .1, .2)      # eye


def three(k, cz, w, h, y=.1):
    """The number window, showing how many yellow ducks."""
    k.box("brass", 0, y + .1, cz - h / 2 - .14, w + .24, .24, h + .28)
    k.box("white", 0, y, cz - h / 2, w, .12, h, text="3", ink="black", letter=4)
