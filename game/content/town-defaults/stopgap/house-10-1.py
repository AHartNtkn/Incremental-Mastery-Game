"""A parcel with a shed beside it. It stands in for a building 10 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", -1.3, 0, 0, 4.8, 4, 5)
    k.box("tape", -1.3, -.05, 0, .7, 4.1, 5.06)
    k.box("card", 2.6, .4, 0, 3, 3.2, 2.8)
    k.gable("card", 2.6, .2, 2.8, 3.5, 3.6, 1.4)
    k.door(2.6, .4, mat="white")
    k.windows((-2.8, .2), 0, .9)
    k.windows((-2.8, .2), 0, 3.1)
