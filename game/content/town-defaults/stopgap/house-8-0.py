"""A cardboard box with a pitched lid. It stands in for a building 8 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 5.4, 3.8, 3.6)
    k.gable("card", 0, -.2, 3.6, 6, 4.2, 2.4)
    k.box("tape", 0, -.05, 2.5, .8, .1, 1.1)
    k.door(0, 0, w=1.3, mat="white")
    k.windows((-1.8, 1.8), 0, .9)
