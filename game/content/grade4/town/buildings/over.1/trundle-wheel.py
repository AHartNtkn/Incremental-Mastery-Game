"""Trundle Wheel: leaning by the end of the office, ready to be rolled off to measure the street."""

LIFE = dict(does="roll wheel", out=True)


def draw(k):
    k.disc("black", 4.18, -.85, .52, .52, .16)
    k.disc("white", 4.18, -.88, .52, .38, .1)
    k.box("red", 4.18, -.9, .18, .12, .04, .68, no_shadow=True)
    k.box("red", 4.18, -.9, .47, .68, .04, .12, no_shadow=True)
    k.leaning("teal", 4.18, .52, 4.42, 2.25, -.98, .2, .1)
    k.box("black", 4.35, -1.0, 2.2, .5, .16, .22)
