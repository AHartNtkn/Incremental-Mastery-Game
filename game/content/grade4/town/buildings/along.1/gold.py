"""The can turned golden at rim, spout and handle."""
import math


def draw(k):
    y, base = 2.0, 5.2
    k.cyl("brass", .9, y, base + 2.5, 1.552, .235)
    k.cyl("navy", .9, y, base + 2.73, 1.1, .02)
    k.leaning("brass", -.85, base + .83, -2.65, base + 1.5, y - .81, .6, .5)
    for i in range(36):
        a = math.pi * i / 35
        x = 2.1 + .9 * math.sin(a)
        if x > 2.5:
            k.ball("cheese", x, y - .02, base + .5 + (1 - math.cos(a)), .235)
