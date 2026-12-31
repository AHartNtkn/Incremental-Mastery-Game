"""A smooth cream wall that stands up behind the point."""
import math


def draw(k):
    # leaving a round place for the point and its lamps
    for i in range(19):
        z = 2.0 + i * .1
        dz = z + .05 - 2.51
        gap = math.sqrt(max(0, 1.17 ** 2 - dz * dz))
        for side in (-1, 1):
            k.box("cream", side * (1.7 + gap) / 2, .55, z, 1.7 - gap, .35, .1)
