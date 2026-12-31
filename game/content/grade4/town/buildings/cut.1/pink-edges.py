"""A red edge sewn along the top and bottom of the ribbon."""


def draw(k):
    for side in (-1, 1):
        for z in (3.05, 5.35):
            k.box("red", side * 2.45, -.94, z, 3.3, .06, .25)
