"""A cream face and a gold star over the round window, high in the middle of the hill."""
import math


def draw(k):
    z = 3.33
    k.disc("cream", 0, -.14, z, .62, .14, no_shadow=True)
    for i in range(5):   # the star's five points
        a = math.pi / 2 + i * 2 * math.pi / 5
        for j in range(5):
            r = j * .1
            k.disc("yellow", r * math.cos(a), -.18, z + r * math.sin(a), .19 - j * .032, .05, colour="#ffd414", no_shadow=True)
