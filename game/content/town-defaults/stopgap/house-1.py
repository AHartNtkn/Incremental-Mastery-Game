"""A cardboard box standing in for a building that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 6.4, 3.8, 3)
    k.box("tape", 0, 0, 2.96, .9, 3.8, .1)
    k.box("card", 1, .9, 3, 3.4, 2.4, 2.2)
    k.box("tape", 1, .86, 3, .6, 2.48, 2.24)
    k.door(-1.6, 0, w=1.4, h=1.8, mat="white")
    k.windows((.6, 2.1), 0, .9)
