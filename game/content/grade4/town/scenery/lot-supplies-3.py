"""Parcels waiting to be put away."""


def draw(k):
    k.box("card", -1.7, 1, 0, 2.8, 2.2, 1.9)
    k.box("tape", -1.7, .95, 0, .5, 2.3, 1.95)
    k.box("card", 1.5, 1.2, 0, 2.4, 2, 1.4)
    k.box("tape", 1.5, 1.15, 0, .4, 2.1, 1.45)
    k.turned("card", -1.4, 2, 1.95, 1.7, 1.4, 1.2, .2)
    k.turned("teal", 1.6, 2.1, 1.45, 1.4, 1.1, .7, -.2)
    k.box("purple", 3.3, .5, 0, .9, .9, .9)
