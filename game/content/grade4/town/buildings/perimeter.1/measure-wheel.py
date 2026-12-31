"""Measuring Wheel: roll it the whole way round anything and it counts how far. It rests on its stand by the door."""
import math


def draw(k):
    x, y, r = -2.75, -1.65, .95
    z = r + .12
    k.box("darkwood", x, y + .1, 0, 1.4, .5, .16)                          # the stand
    k.disc("red", x, y, z, r, .25)                                        # its tyre
    k.disc("white", x, y - .05, z, r - .26, .1, colour="#a5da74")         # open between the spokes
    for i in range(3):                                                    # six spokes
        a = math.pi / 2 + i * math.pi / 3
        dx, dz = (r - .2) * math.cos(a), (r - .2) * math.sin(a)
        k.leaning("navy", x - dx, z - dz, x + dx, z + dz, y - .12, .14, .06)
    for i in range(8):                                                    # a mark for each step of the way
        a = i * math.pi / 4
        k.disc("white", x + (r - .13) * math.cos(a), y - .08, z + (r - .13) * math.sin(a), .1, .1)
    k.leaning("yellow", x, z, x + 1.15, z + 1.3, y - .25, .24, .12)        # the handle
    k.box("navy", x + 1.2, y - .3, z + 1.24, .55, .16, .26)
    k.disc("yellow", x, y - .3, z, .22, .12)
