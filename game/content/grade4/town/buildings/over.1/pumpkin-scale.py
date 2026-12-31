"""Pumpkin Scale: a kitchen scale with a dial, and a pumpkin sitting in its pan."""

LIFE = dict(does="weigh", at=(.45, -1.15, 0), face="right")


def draw(k):
    k.box("teal", 1.22, -1.05, 0, .82, .55, .8)
    k.disc("white", 1.22, -1.12, .42, .28, .08)
    k.box("red", 1.29, -1.15, .42, .1, .04, .22, no_shadow=True)
    k.box("metal", 1.22, -1.05, .8, .95, .6, .1)
    k.ball("orange", 1.22, -.78, 1.2, .42, .85)
    k.box("pine", 1.22, -.8, 1.5, .14, .14, .25)
