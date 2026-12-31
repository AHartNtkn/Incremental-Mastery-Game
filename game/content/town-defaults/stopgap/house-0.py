"""A cardboard box standing in for a building that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 5.6, 3.8, 3.4)
    k.gable("card", 0, -.2, 3.4, 6.2, 4.2, 2)
    k.box("tape", 0, -.05, 2.3, .8, .1, 1.1)
    k.door(0, 0, w=1.4, h=1.8, mat="white")
    k.windows((-1.8, 1.8), 0, .9)
