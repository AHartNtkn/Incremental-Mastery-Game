"""A big box with a smaller one on each side. It stands in for a building 12 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 0, .5, 0, 5, 4, 5.4)
    k.box("tape", 0, .44, 0, .8, 4.1, 5.46)
    for side in (-1, 1):
        k.box("lightwood", side * 3.5, 0, 0, 2.2, 4, 3)
        k.window(side * 3.5, 0, 1)
        k.windows((side * 1.5,), .5, 3.4)
        k.window(side * 1.5, .5, .9)
    k.door(0, .5, w=1.6, h=2.1, mat="white")
