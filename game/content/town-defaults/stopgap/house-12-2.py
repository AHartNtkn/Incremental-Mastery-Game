"""A long, low cardboard hall with a tower. It stands in for a building 12 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 1.2, 0, 0, 6.6, 3.8, 3)
    k.gable("card", 1.2, -.3, 3, 7, 4.4, 2, ridge="x")
    k.box("lightwood", -3.2, 0, 0, 2.6, 3, 6.2)
    k.pyramid("card", -3.2, -.2, 6.2, 3, 3.4, 1.8)
    k.window(-3.2, 0, 4.2)
    k.window(-3.2, 0, 1)
    k.door(.2, 0, w=1.6, mat="white")
    k.windows((2.2, 3.6), 0, .9)
