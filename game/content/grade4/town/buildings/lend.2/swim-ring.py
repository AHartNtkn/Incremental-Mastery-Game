"""A swim ring hung on the chocolate, in four quarters, red and white."""
import math


def draw(k):
    for i in range(40):
        t = 2 * math.pi * (i + .5) / 40
        k.ball("red" if (i // 10) % 2 == 0 else "white", -1.59 + .5 * math.cos(t), .34, 4.85 + .5 * math.sin(t), .2)
