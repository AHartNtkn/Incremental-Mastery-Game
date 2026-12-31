"""Parcel Slide: the chute the parcels came down, now the quickest way off the roof."""

LIFE = dict(does="slide", at=(-3.2, .6, 3.7), face="left")


def draw(k):
    # the chute, down to a flat run-out
    k.leaning("yellow", -4.2, .55, -2.9, 3.75, -.75, .4, .8)
    k.leaning("orange", -4.2, .95, -2.9, 4.15, -.85, .24, .12)
    k.leaning("orange", -4.2, .95, -2.9, 4.15, .0, .24, .12)
    k.box("yellow", -4.3, -.75, .2, .75, .8, .3)
    k.box("purple", -3.6, -.2, 0, .22, .22, 1.6)
