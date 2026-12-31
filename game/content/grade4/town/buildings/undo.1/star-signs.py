"""A great gold star on a blue board at each end of the sum."""
import math


def draw(k):
    for s in (-1, 1):
        x, z = s * 3.35, 7.05
        k.box("navy", x, .42, 6.25, 1.27, .3, 1.65)
        k.disc("lamp", x, .3, z, .26, .1)
        for i in range(5):
            a = math.pi / 2 + i * 2 * math.pi / 5
            for j, r in enumerate((.19, .13, .08)):
                d = .28 + .15 * j
                k.disc("lamp", x + d * math.cos(a), .3, z + d * math.sin(a), r, .1)
