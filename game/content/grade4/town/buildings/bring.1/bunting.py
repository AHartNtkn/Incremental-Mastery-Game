"""Party bunting strung between two poles behind the stairs."""
import math


def draw(k):
    y = 2.5
    ends = ((-.15, 7.2), (4.93, 4.6))
    for x, z in ends:
        k.box("black", x, y, 0, .1, .1, z)
        k.ball("brass", x, y, z + .1, .06)
    (x0, z0), (x1, z1) = ends
    k.rope(x0, z0, x1, z1, y, "black", .35)
    for i in range(1, 8):
        t = i / 8
        x, z = x0 + (x1 - x0) * t, z0 + (z1 - z0) * t - 4 * .35 * t * (1 - t)
        k.box(("red", "yellow", "teal")[i % 3], x, y - .1, z - .75, .42, .08, .7)
