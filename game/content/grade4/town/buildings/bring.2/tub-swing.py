"""Tub Swing: a spare share tub hung on two ropes from an arm of the rack, big enough to sit in."""

LIFE = dict(does="swing", at=(4.07, .5, 1.3), face="front")


def draw(k):
    k.box("purple", 3.92, .7, 7.0, 1.4, .3, .3)
    k.leaning("purple", 3.2, 5.9, 4.1, 7.05, .72, .2, .2)
    for x in (3.62, 4.52):
        k.box("darkwood", x, .6, 2.0, .12, .12, 5.0)
    k.cyl("cream", 4.07, .6, 1.05, .57, 1.0)
    k.cyl("purple", 4.07, .6, 1.35, .6, .35)
    k.cyl("white", 4.07, .6, 2.0, .63, .16)
    k.cyl("red", 4.07, .6, 2.16, .46, .12)
