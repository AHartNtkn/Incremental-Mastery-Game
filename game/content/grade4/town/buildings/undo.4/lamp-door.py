"""A great striped arch and a lantern over the door they all come home through."""
import math


def draw(k):
    for x in (-.64, .64):
        for i in range(6):
            k.box("chalk" if i % 2 else "red", 2.25 + x, .2, 2.35 + .5 * i, .2, .1, .5)
    for i in range(9):
        a = math.pi * i / 8
        k.ball("red" if i % 2 == 0 else "chalk", 2.25 + .63 * math.cos(a), .25, 5.35 + .65 * math.sin(a), .16)
    k.box("black", 2.25, .18, 5.3, .08, .05, .7)
    k.ball("lamp", 2.25, .08, 5.05, .34)
