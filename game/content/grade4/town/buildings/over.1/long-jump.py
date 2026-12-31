"""Jumping Pit: raked sand, a red pennant, and a red X where each jump landed."""
import math

LIFE = dict(does="long jump", at=(2.0, -.7, .2), face="right")


def draw(k):
    k.box("darkwood", 2.65, -1.2, 0, 1.8, 1.1, .16)
    k.box("shavings", 2.65, -1.08, .06, 1.62, .9, .14, colour="#e4bd83")
    for x, y in ((2.2, -.75), (2.85, -.5)):
        for a in (math.pi / 4, -math.pi / 4):
            k.turned("red", x, y, .2, .7, .18, .05, a, no_shadow=True)
    k.box("black", 3.45, -.55, .1, .1, .1, 1.4)
    for i, w in enumerate((.3, .65, .3)):   # the pennant, pointing left
        k.box("red", 3.42 - w / 2, -.57, 1.05 + i * .15, w, .05, .15)
