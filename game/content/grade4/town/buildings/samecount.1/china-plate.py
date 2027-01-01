"""A blue rim round the plate, so it is the best china."""
import math


def draw(k):
    for i in range(80):
        a = 2 * math.pi * i / 80
        if math.sin(a) > .8 and abs(math.cos(a) + .05) < .45:
            continue          # the far side, hidden behind the cherry and the slice
        k.ball("blue", -2.65 + 1.18 * math.cos(a), 1.4 + 1.18 * math.sin(a), 3.08, .16)
