"""Cherries sitting along the rim of the tin."""
import math


def draw(k):
    for x in (-2.05, -1.65, -1.25, 1.25, 1.65, 2.05):
        k.ball("apple", x, 2.4 - math.sqrt(2.42 ** 2 - x * x), 3.0, .24)
