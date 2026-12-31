"""A cardboard box standing in for a building that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 5, 3.6, 5.4)
    for side in (-1, 1):
        k.leaning("card", side * 2.5, 5.4, side * 3.5, 6.1, 0, .14, 3.6)
    k.box("black", 0, .3, 5.32, 4.4, 3, .1)
    k.box("tape", 0, -.04, 2.7, 5.04, .1, .5)
    k.door(0, 0, w=1.4, h=1.8, mat="white")
    k.windows((-1.4, 1.4), 0, 3.6)
