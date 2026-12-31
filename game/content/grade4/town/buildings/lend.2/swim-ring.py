"""A swim ring in four quarters, red and white, hung on a round navy board on the wrapper."""
import math


def draw(k):
    k.disc("navy", -.43, -.17, 3.45, .66, .08)
    for i in range(48):
        t = 2 * math.pi * (i + .5) / 48 + math.pi / 4
        k.ball("red" if i // 12 % 2 == 0 else "white", -.43 + .5 * math.cos(t), -.22, 3.45 + .5 * math.sin(t), .17)
