"""A long cardboard box with its flaps open. It stands in for a building 10 units wide that isn't drawn yet."""


def draw(k):
    k.box("card", 0, 0, 0, 7.2, 4, 3.8)
    k.box("darkwood", 0, .3, 3.8, 6.6, 3.4, .06)
    for side in (-1, 1):
        k.leaning("card", side * 3.6, 3.8, side * 4.3, 5.2, 0, .16, 4)
    k.box("tape", 0, -.05, 1.9, 7.2, .1, .3)
    k.door(-1.8, 0, w=1.6, h=1.5, mat="white")
    k.windows((.2, 1.6, 2.9), 0, .6, h=.9)
    k.windows((-2.4, 0, 2.4), 0, 2.5, h=.8)
