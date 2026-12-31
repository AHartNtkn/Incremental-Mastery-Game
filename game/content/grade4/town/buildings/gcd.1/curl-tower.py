"""The clear tower at the left end, full of long curls of pencil, under its red lid."""
import math


def draw(k):
    x = -4.06
    k.box("metal", x, .1, 0, 1.66, 2.6, .5)
    k.box("navy", x, .3, .5, 1.6, 2.2, 3.0)
    # each curl a thin ribbon of wood with its pencil's paint along the outer edge
    for dx, cz, edge, start in ((-.14, 1.12, "yellow", 2.3), (.14, 2.05, "red", -.9), (-.14, 2.98, "yellow", 1.0)):
        for i in range(50):
            t = i / 49
            a = start + t * 5.0
            r = .5 - .08 * t + .035 * math.sin(a * 7)
            k.ball("shavings", x + dx + (r - .09) * math.sin(a), .2, cz + (r - .09) * math.cos(a), .11)
            k.ball(edge, x + dx + (r + .06) * math.sin(a), .12, cz + (r + .06) * math.cos(a), .075)
    for side in (-.75, .75):
        k.box("metal", x + side, .1, .5, .16, .3, 3.0)
    k.box("red", x, .1, 3.5, 1.66, 2.6, .5)
    k.box("cream", x, .06, 3.5, 1.7, 2.68, .16)
