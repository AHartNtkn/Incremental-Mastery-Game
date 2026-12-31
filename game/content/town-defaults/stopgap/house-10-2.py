"""A cardboard barn, its ridge along the street. It stands in for a building 10 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 7, 4, 3)
    k.gable("lightwood", 0, -.4, 3, 7.6, 4.8, 2.8, ridge="x")
    k.box("tape", -2, .6, 4.2, .9, .9, 1.6)
    k.door(0, 0, w=2, h=2, mat="white")
    k.windows((-2.4, 2.4), 0, .9)
