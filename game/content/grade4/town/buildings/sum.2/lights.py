"""A ring of little lamps round the point."""
import math


def draw(k):
    for i in range(10):
        a = math.tau * (i + .5) / 10
        k.ball("yellow", .93 * math.cos(a), .25, 2.81 + .93 * math.sin(a), .17, no_shadow=True)
