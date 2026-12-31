"""A roll of tape and a box of clips."""
import math


def draw(k):
    k.disc("tape", -1.5, 1.6, 1.9, 1.9, 1.3)
    k.disc("card", -1.5, 1.52, 1.9, 1.15, .1)
    k.disc("black", -1.5, 1.46, 1.9, .85, .1)
    k.box("purple", 2, 1, 0, 2.8, 2.2, 1.2)
    k.box("black", 2, 1.2, 1.15, 2.4, 1.8, .08)
    for i in range(7):
        k.ball(("red", "yellow", "blue", "green")[i % 4], 1.1 + .3 * i, 1.6 + .5 * math.sin(i * 2), 1.4, .3)
    k.bush(-3.4, .7, mat="lightleaf")
