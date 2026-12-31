"""Two tall flowers in pots, one at each end, for the butterfly to sip."""
import math


def draw(k):
    for side in (-1, 1):
        x, y = side * 5.3, -1.38
        k.cone("purple", x, y, 0, .42, .6, .75)
        k.cyl("lightleaf", x, y, .7, .14, 1.15)
        for turn in (-1, 1):
            k.ball("leaf", x + turn * .36, y - .05, 1.15, .28)
        for i in range(6):
            a = math.pi / 2 + i * math.pi / 3
            k.ball("orange", x + .42 * math.cos(a), y, 2.1 + .46 * math.sin(a), .32)
        k.ball("yellow", x, y - .2, 2.1, .32)
