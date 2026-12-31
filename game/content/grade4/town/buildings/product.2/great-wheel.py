"""The screw grows taller and carries a great golden wheel."""
import math


def draw(k):
    k.cyl("metal", 0, .65, 8.45, .34, 1.55)
    for i in range(72):
        a = i * math.tau / 72
        k.ball("yellow", 1.37 * math.cos(a), .65 + 1.37 * math.sin(a), 10.0, .2)
    for i in range(8):
        a = i * math.tau / 8
        k.ball("yellow", 1.37 * math.cos(a), .65 + 1.37 * math.sin(a), 10.1, .27)
        if i % 2 == 0:
            for t in range(1, 10):
                k.ball("yellow", t * .14 * math.cos(a), .65 + t * .14 * math.sin(a), 10.0, .12)
    k.ball("red", 0, .65, 10.2, .42)
