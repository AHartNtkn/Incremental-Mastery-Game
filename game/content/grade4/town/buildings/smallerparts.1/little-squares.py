"""Ridges that cut every third of the waffle into four little squares."""


def draw(k):
    top = 3.7
    for t in range(3):
        cx = (t - 1) * 2.25
        k.box("bread", cx, .15, top + .3, .24, 3.8, .31)
        k.box("bread", cx, 1.85, top + .3, 1.92, .4, .31)
