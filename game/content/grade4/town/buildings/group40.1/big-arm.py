"""Stripy Arm: warning stripes along the crane's arm and a heavy weight to balance it."""


def draw(k):
    k.box("orange", 4.73, .5, 7.4, .5, .4, .45)
    k.box("metal", 4.76, .45, 6.2, .44, .7, 1.2)
    for i in range(6):
        k.box("black", -.55 + .7 * i, .47, 7.42, .34, .04, .4)
