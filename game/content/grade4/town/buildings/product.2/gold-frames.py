"""A golden frame for the 2 +."""


def draw(k):
    for z in (3.2, 5.82):
        k.box("yellow", -3.7, .36, z, 2.48, .06, .24)
    for side in (-1.14, 1.14):
        k.box("yellow", -3.7 + side, .36, 3.2, .2, .06, 2.9)
